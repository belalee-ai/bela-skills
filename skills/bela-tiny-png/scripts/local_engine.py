# -*- coding: utf-8 -*-
"""
本地零 Key 离线图像处理引擎（基于 Pillow，可选 pillow-heif / macOS sips / ffmpeg）

无需上传原图、无需 TinyPNG API Key、无月度配额上限。
支持与 TinyPNG 模式一致的 16 个社交平台预设、4 种缩放方式、格式转换与 EXIF 控制。
"""

import io
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from presets import PRESETS
from utils import HEIC_EXTENSIONS


def get_pillow():
    try:
        from PIL import Image, ImageColor, ImageOps, features
        return Image, ImageColor, ImageOps, features
    except ImportError:
        print("❌ 本地模式需要 Pillow 库")
        print("   请运行：pip install pillow --break-system-packages")
        sys.exit(2)


def has_pillow():
    try:
        import PIL  # noqa: F401
        return True
    except ImportError:
        return False


def has_avif_support():
    try:
        from PIL import features
        if features.check("avif"):
            return True
    except Exception:
        pass
    try:
        import pillow_avif  # noqa: F401
        return True
    except ImportError:
        return False


def _heic_to_temp_via_sips(img_path):
    """macOS 无 pillow-heif 时，用系统自带 sips 转换 HEIC 到临时 JPEG。"""
    sips = shutil.which("sips")
    if not sips:
        return None
    tmp = tempfile.NamedTemporaryFile(prefix="bela_heic_", suffix=".jpg", delete=False)
    tmp.close()
    res = subprocess.run(
        [sips, "-s", "format", "jpeg", "-s", "formatOptions", "92", str(img_path), "--out", tmp.name],
        capture_output=True, text=True,
    )
    if res.returncode == 0 and Path(tmp.name).exists() and Path(tmp.name).stat().st_size > 0:
        return Path(tmp.name)
    Path(tmp.name).unlink(missing_ok=True)
    return None


def _open_image(img_path, Image, ImageOps, heic_mod):
    """打开位图（自动处理 HEIC 与 EXIF 旋转）。返回 (Image, raw_exif_bytes, temp_path_or_None)。"""
    src = Path(img_path)
    tmp_path = None

    if src.suffix.lower() in HEIC_EXTENSIONS:
        if heic_mod.ensure_support():
            tmp_path = heic_mod.heic_to_temp_jpeg(src)
            src = tmp_path
        else:
            tmp_path = _heic_to_temp_via_sips(src)
            if tmp_path is None:
                return None, None, None
            src = tmp_path

    im = Image.open(src)
    im.load()
    raw_exif = im.info.get("exif")
    im = ImageOps.exif_transpose(im)
    return im, raw_exif, tmp_path


def _resize_image(im, method, width, height, Image, ImageOps):
    """实现 scale / fit / cover / thumb 四种缩放模式。"""
    orig_w, orig_h = im.size
    resampling = getattr(Image, "Resampling", Image).LANCZOS

    if method == "scale":
        if width and height:
            target = (width, height)
        elif width:
            if width >= orig_w:
                return im
            target = (width, max(1, round(orig_h * width / orig_w)))
        elif height:
            if height >= orig_h:
                return im
            target = (max(1, round(orig_w * height / orig_h)), height)
        else:
            return im
        return im.resize(target, resampling)

    if method == "fit":
        tw = width or orig_w
        th = height or orig_h
        copy_im = im.copy()
        copy_im.thumbnail((tw, th), resampling)
        return copy_im

    if method in ("cover", "thumb"):
        tw = width or orig_w
        th = height or orig_h
        # 略微偏上构图（0.42）避免人像切头
        return ImageOps.fit(im, (tw, th), method=resampling, centering=(0.5, 0.42))

    return im


def _filter_exif(im, raw_exif, preserve_fields):
    """
    根据 --preserve 字段筛选 EXIF；未传 --preserve 时默认剥离全部元数据。
    由于像素已通过 exif_transpose 摆正，保留 EXIF 时必须把 Orientation (274) 重置为 1，
    并同步清理 Exif Sub-IFD (0x8769) 中的拍摄时间字段避免残留。
    """
    if not preserve_fields or not raw_exif:
        return None
    fields = set(preserve_fields)
    try:
        from PIL import Image
        exif = Image.Exif()
        exif.load(raw_exif)
        # 像素已经 exif_transpose 摆正，Orientation 必须置 1 防止二次旋转
        exif[274] = 1
        if "copyright" not in fields:
            exif.pop(33432, None)
        if "creation" not in fields:
            for tag in (306, 36867, 36868, 36880, 36881, 36882):
                exif.pop(tag, None)
            sub_ifd = exif.get_ifd(0x8769)
            if sub_ifd:
                for tag in (36867, 36868, 36880, 36881, 36882):
                    sub_ifd.pop(tag, None)
        if "location" not in fields:
            exif.pop(34853, None)
            if hasattr(exif, "_ifds"):
                exif._ifds.pop(0x8825, None)
        return exif.tobytes()
    except Exception:
        return None


def _flatten_alpha(im, background, Image, ImageColor):
    """将含透明通道的图片铺底转成 RGB（用于输出 JPEG）。"""
    if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
        rgba = im.convert("RGBA")
        bg_rgb = ImageColor.getrgb(background or "white")[:3]
        canvas = Image.new("RGB", rgba.size, bg_rgb)
        canvas.paste(rgba, mask=rgba.split()[-1])
        return canvas
    return im.convert("RGB")


def _encode_bytes(im, target_ext, quality, background, exif_bytes, Image, ImageColor, features):
    """将处理后的图像编码为目标格式字节流。"""
    ext = target_ext.lower()
    buf = io.BytesIO()

    if ext in (".jpg", ".jpeg"):
        rgb = _flatten_alpha(im, background, Image, ImageColor)
        save_kw = {"format": "JPEG", "quality": quality, "optimize": True, "progressive": True}
        if exif_bytes:
            save_kw["exif"] = exif_bytes
        rgb.save(buf, **save_kw)
        return buf.getvalue(), ".jpg"

    if ext == ".webp":
        save_im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
        save_kw = {"format": "WEBP", "quality": quality, "method": 5}
        if exif_bytes:
            save_kw["exif"] = exif_bytes
        save_im.save(buf, **save_kw)
        return buf.getvalue(), ".webp"

    if ext == ".avif":
        if not has_avif_support():
            raise RuntimeError("当前 Pillow 未启用 AVIF 编码器，请运行 pip install pillow-avif-plugin --break-system-packages，或改用 --convert webp / --engine tinypng")
        save_im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
        save_kw = {"format": "AVIF", "quality": quality}
        if exif_bytes:
            save_kw["exif"] = exif_bytes
        save_im.save(buf, **save_kw)
        return buf.getvalue(), ".avif"

    # PNG：比较无损优化与 256 色自适应量化（类似 TinyPNG 原理），有损质量 < 95 时选体积更小者
    im_png = im if im.mode in ("RGB", "RGBA", "L", "LA", "P") else im.convert("RGBA")
    im_png.save(buf, format="PNG", optimize=True, compress_level=9)
    best = buf.getvalue()

    if quality < 95:
        try:
            q_buf = io.BytesIO()
            if im_png.mode in ("RGBA", "LA"):
                quant = im_png.convert("RGBA").quantize(colors=256, method=Image.Quantize.FASTOCTREE)
            else:
                quant = im_png.convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT)
            quant.save(q_buf, format="PNG", optimize=True, compress_level=9)
            cand = q_buf.getvalue()
            if len(cand) < len(best):
                best = cand
        except Exception:
            pass

    return best, ".png"


def process_one_local(job, opts, cache_obj, heic_mod, cache_mod):
    """本地零 Key 处理单个任务：打开 → 缩放 → 格式编码 → 落盘 → 记缓存。"""
    Image, ImageColor, ImageOps, features = get_pillow()
    img = job["input"]
    out = job["output"]
    before_size = img.stat().st_size
    quality = int(opts.get("quality", 82))

    im, raw_exif, tmp_path = _open_image(img, Image, ImageOps, heic_mod)
    if im is None:
        return {
            "ok": False,
            "error_type": "heic-skipped",
            "error": "HEIC 文件需要 pillow-heif（macOS 也可使用自带 sips）",
            "before": before_size,
        }

    try:
        # 1. Resize
        if job["preset"]:
            preset = PRESETS[job["preset"]]
            im = _resize_image(im, preset["method"], preset["width"], preset["height"], Image, ImageOps)
        elif opts.get("resize_method"):
            im = _resize_image(im, opts["resize_method"], opts.get("width"), opts.get("height"), Image, ImageOps)

        # 2. EXIF 过滤
        exif_bytes = _filter_exif(im, raw_exif, opts.get("preserve_fields"))

        # 3. 确定编码格式
        background = opts.get("background")
        if job["mime"] == "image/*":
            # auto 模式：比较 WebP 与原后缀，自动选体积更小者
            candidates = []
            for ext in (".webp", out.suffix.lower() if out.suffix else ".jpg"):
                try:
                    data, chosen_ext = _encode_bytes(im, ext, quality, background, exif_bytes, Image, ImageColor, features)
                    candidates.append((len(data), data, chosen_ext))
                except Exception:
                    pass
            if not candidates:
                raise RuntimeError("auto 模式编码失败")
            candidates.sort(key=lambda x: x[0])
            _, data, chosen_ext = candidates[0]
            out = out.with_suffix(chosen_ext)
            job["output"] = out
        else:
            data, _ = _encode_bytes(im, out.suffix or ".jpg", quality, background, exif_bytes, Image, ImageColor, features)

        # 4. 仅纯压缩且原图无 EXIF 元数据（避免透传泄露 GPS/EXIF 或未旋转原图）时，若编码更大则保留原图拷贝
        pure_compress = (
            not job["preset"]
            and not opts.get("resize_method")
            and not job["mime"]
            and not opts.get("preserve_fields")
            and not raw_exif
            and img.suffix.lower() not in HEIC_EXTENSIONS
        )
        out.parent.mkdir(parents=True, exist_ok=True)
        if pure_compress and len(data) >= before_size:
            if out.resolve() != img.resolve():
                shutil.copy2(img, out)
            after_size = out.stat().st_size
        else:
            with open(out, "wb") as f:
                f.write(data)
            after_size = len(data)

        # 5. 写入缓存
        try:
            file_hash = cache_mod.file_sha256(img)
            op_sig = cache_mod.operation_signature(opts)
            ck = cache_mod.make_cache_key(file_hash, op_sig, job["preset"], job["mime"])
            cache_mod.add_entry(cache_obj, ck, img, out, before_size, after_size)
        except Exception:
            pass

        return {"ok": True, "before": before_size, "after": after_size}
    except Exception as e:
        return {"ok": False, "error_type": "local", "error": str(e), "before": before_size}
    finally:
        if tmp_path and tmp_path.exists():
            tmp_path.unlink(missing_ok=True)
