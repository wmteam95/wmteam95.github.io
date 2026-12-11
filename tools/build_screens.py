"""Skrinshotlarni sahifa uchun tayyorlaydi.

raw/<dastur-id>/ papkasidagi rasmlar (png, jpg, webp) nomi bo'yicha tartiblanadi
va har biri uchun 3 xil o'lcham yaratiladi:
  screens/<id>-N.webp    — to'liq ekranda ko'rish uchun
  screens/<id>-N-m.webp  — kartochka uchun (yengil)
  screens/<id>-N-t.webp  — kichik nusxa (faqat Windows)
So'ng apps.json dagi shu dasturning "screenshots" ro'yxati yangilanadi.
GitHub Actions har safar raw/ yoki apps.json o'zgarganda buni o'zi ishga tushiradi.
"""
import json
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW, OUT, APPS = ROOT / "raw", ROOT / "screens", ROOT / "apps.json"
EXT = {".png", ".jpg", ".jpeg", ".webp"}
SIZES = {
    "Windows": {"": (1600, 1600), "-m": (960, 960), "-t": (240, 240)},
    "Android": {"": (900, 1950), "-m": (480, 1040)},
}


def save(im, box, path):
    im = im.copy()
    im.thumbnail(box, Image.LANCZOS)
    im.save(path, "WEBP", quality=82, method=6)


def main():
    apps = json.loads(APPS.read_text(encoding="utf-8"))
    OUT.mkdir(exist_ok=True)
    expected = set()
    for app in apps:
        folder = RAW / app["id"]
        files = sorted(p for p in folder.glob("*") if p.suffix.lower() in EXT) if folder.is_dir() else []
        shots = []
        for n, src in enumerate(files, 1):
            im = Image.open(src).convert("RGB")
            for suffix, box in SIZES.get(app.get("platform"), SIZES["Windows"]).items():
                name = f"{app['id']}-{n}{suffix}.webp"
                save(im, box, OUT / name)
                expected.add(name)
            shots.append(f"screens/{app['id']}-{n}.webp")
        app["screenshots"] = shots
    for old in OUT.glob("*.webp"):
        if old.name not in expected:
            old.unlink()
    APPS.write_text("[\n" + ",\n".join(json.dumps(a, ensure_ascii=False) for a in apps) + "\n]\n", encoding="utf-8")
    print(f"{len(expected)} ta rasm tayyor")


if __name__ == "__main__":
    main()
