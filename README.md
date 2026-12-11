# Valijon Maxmudov — Loyihalar

Bepul Windows va Android dasturlarim bir sahifada: **https://wmteam95.github.io**

## Yangi dastur qo'shish

1. `apps.json` faylini oching va ✏️ (Edit) tugmasini bosing. Ro'yxat oxiriga yangi yozuv qo'shing (oldingi qatordan keyin vergul qo'yishni unutmang):

```json
{"id":"repo-nomi","name":"Dastur nomi","platform":"Android","tagline":"Bir qatorlik shior","desc":"Qisqa tavsif, 1–2 gap.","screenshots":[],"url":"https://github.com/wmteam95/repo-nomi"}
```

- `platform`: `Windows` yoki `Android`
- `url`: "Yuklab olish" tugmasi ochadigan sahifa
- `note` (ixtiyoriy): kartochka ostidagi kichik izoh

2. Skrinshotlarni `raw/repo-nomi/` papkasiga yuklang: **Add file → Upload files**, so'ng yuqoridagi yo'lga papka nomini yozing. Rasmlar nomi bo'yicha tartiblanadi (`01.png`, `02.png` …), birinchisi asosiy rasm bo'ladi.

Qolganini GitHub o'zi qiladi: rasmlarni kichraytiradi, `apps.json` ga yozadi va 1–2 daqiqada sahifa yangilanadi.

## Skrinshotni yangilash

Dastur yangilanganda `raw/repo-nomi/` dagi eski rasmni xuddi shu nom bilan yangisiga almashtiring yoki o'chirib, yangisini yuklang.

## Tuzilma

| Papka / fayl | Vazifasi |
|---|---|
| `index.html` | Sahifaning o'zi |
| `apps.json` | Dasturlar ro'yxati |
| `raw/` | Asl skrinshotlar (siz yuklaysiz) |
| `screens/` | Sahifa uchun tayyorlangan rasmlar (avtomatik) |
| `tools/build_screens.py` | Rasmlarni tayyorlovchi skript |
