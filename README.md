# Valijon Maxmudov — Loyihalar

Bepul Windows va Android dasturlarim bir sahifada: **https://wmteam95.github.io**

## Yangi dastur qo'shish

Sahifadagi barcha dasturlar `apps.json` faylidan olinadi. Yangi dastur qo'shish uchun shu faylga bitta yozuv qo'shing:

```json
{"id":"repo-nomi","name":"Dastur nomi","platform":"Windows","desc":"Qisqa tavsif","screenshot":"screens/repo-nomi.webp","url":"https://github.com/wmteam95/repo-nomi"}
```

- `platform`: `Windows` yoki `Android`
- `screenshot`: rasmni `screens/` papkasiga yuklang (bo'sh qoldirilsa, "Skrinshot tez orada" chiqadi)
- `url`: "Yuklab olish" tugmasi ochadigan sahifa

Fayl GitHub'ning o'zida ✏️ (Edit) tugmasi bilan tahrirlanadi, sahifa 1–2 daqiqada yangilanadi.
