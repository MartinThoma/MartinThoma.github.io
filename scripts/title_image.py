"""
Generate an AI title image for a blog article with OpenAI GPT Image
(or Gemini Nano Banana Pro with --gemini).

    python scripts/title_image.py images/2016/05/tools-for-academia.jpg "scene description"

The scene description says *what* to show; the shared style below keeps all
title images consistent (soft flat illustration, no text, 16:9). Needs
OPENAI_API_KEY (or GOOGLE_API_KEY) in the environment. The result is a
1376x768 JPEG below 500 KB, the size of the earlier Gemini title images.
"""

import base64
import io
import json
import os
import sys
import urllib.request
from pathlib import Path

from PIL import Image

GEMINI_MODEL = "gemini-3-pro-image"
OPENAI_MODEL = os.environ.get("TITLE_IMAGE_MODEL", "gpt-image-2")
STYLE = (
    "Soft, friendly flat digital illustration with gentle gradients and a light, "
    "airy colour palette, like an editorial blog header. Clean composition with one "
    "clear focal point, slightly isometric or frontal view. No text, no letters, no "
    "numbers, no logos, no brand names, no watermarks, no UI text. 16:9 landscape."
)


def generate_gemini(scene: str) -> Image.Image:
    body = {
        "contents": [{"parts": [{"text": f"{scene}\n\nStyle: {STYLE}"}]}],
        "generationConfig": {
            "responseModalities": ["IMAGE"],
            "imageConfig": {"aspectRatio": "16:9", "imageSize": "1K"},
        },
    }
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent",
        data=json.dumps(body).encode(),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": os.environ["GOOGLE_API_KEY"],
        },
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.load(resp)
    for cand in data.get("candidates", []):
        for part in cand.get("content", {}).get("parts", []):
            inline = part.get("inlineData") or part.get("inline_data")
            if inline:
                return Image.open(io.BytesIO(base64.b64decode(inline["data"]))).convert("RGB")
    raise RuntimeError(f"no image in response: {json.dumps(data)[:500]}")


def generate_openai(scene: str) -> Image.Image:
    body = {
        "model": OPENAI_MODEL,
        "prompt": f"{scene}\n\nStyle: {STYLE} Keep all important content inside the "
        "central horizontal band; the top and bottom edges will be cropped to 16:9.",
        "size": "1536x1024",
        "quality": "medium",
        "n": 1,
    }
    req = urllib.request.Request(
        "https://api.openai.com/v1/images/generations",
        data=json.dumps(body).encode(),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
        },
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.load(resp)
    img = Image.open(io.BytesIO(base64.b64decode(data["data"][0]["b64_json"]))).convert("RGB")
    # crop the middle 16:9 band
    w, h = img.size
    target_h = round(w * 9 / 16)
    top = (h - target_h) // 2
    return img.crop((0, top, w, top + target_h))


def save(img: Image.Image, out: Path) -> None:
    if img.size != (1376, 768):
        img = img.resize((1376, 768), Image.LANCZOS)
    out.parent.mkdir(parents=True, exist_ok=True)
    for quality in (85, 78, 70, 60):
        img.save(out, "JPEG", quality=quality, optimize=True, progressive=True)
        if out.stat().st_size < 480_000:
            break


def main() -> None:
    args = [a for a in sys.argv[1:] if a != "--gemini"]
    out, scene = Path(args[0]), args[1]
    generate = generate_gemini if "--gemini" in sys.argv else generate_openai
    save(generate(scene), out)
    print(f"{out}: {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
