# Python dict ma'lumot turi.

## Lug'at nima?

Ijtmoiy tarmoqlarda login parol bor.  
Unda odatda login keyin parol kiritasiz.  
Ikkalasi mos kelsa u ochiladi.

Pythondagi dict ham xuddi shu mantiqda ishlaydi.
Unda ma'lumotlar juftlikda saqlanadi:

**Kalit (Key)**: *login*  
**Qiymat (Value)**: *parol*

Dasturlashda bu qoida **"Kalit — Qiymat" (Key — Value)** juftligi deb ataladi.

## Lug'atni qanday yaratamiz?

Pythonda lug'at jingalak qavslar ***"{}"*** bilan yaratiladi.  
Kalit va qiymatni ikki nuqta ***":"*** belgisi bilan ajratiladi.  
Har bir yangi ma'lumotni esa vergul ***","*** bilan ajratiladi.

### Lug'atga misol quyidagicha:

> login_parol = {  
> &emsp;"login1": "parol1",  
> &emsp;"login2": "parol2",  
> &emsp;"login3": "parol3",  
}

**key** bu *login*  
**value** esa *parol*

## Ma'lumotni qanday o'qiymiz?

>print(login_parol["login1"])

Ekranga ***parol1*** degan yozuv chiqadi.

## Ma'lumotni o'zgartirish va yangi ma'lumot qo'shish.

### Lug'atga ma'lumot quyidagicha qo'shiladi yoki yangilandi.

>login_parol[login1] = parol854

Bunda ***key*** mavjud bo'lsa ana shu ***key***ning ***value***si o'zgaradi.  
Agar ***key*** mavjud bo'lmasa ***dect***ga yangi ***key — value*** juftligi qo'shiladi.

## Ma'lumotni o'chirish.

***del keyword***  
***pop() method***  
***popitem() method***

### Code bilan misollar quyidagicha:

> del login_parol["login1"]  
> parol = login_parol.pop("login2", "Topilmadi")  
> login, parol = login_parol.popitem()

### Taqqoslash jadvali.

| Xususiyat | `del` | `pop()` | `popitem()` |
|---|---|---|---|
| Element o‘chiradi | ✅ | ✅ | ✅ |
| Qiymat qaytaradi | ❌ | ✅ | ✅ |
| Qaysi element o‘chiriladi | Siz ko‘rsatgan | Siz ko‘rsatgan | Oxirgisi |
| Default qiymat | ❌ | ✅ | ❌ |
| Key topilmasa | `KeyError` | `KeyError` (default bo‘lmasa) | `KeyError` |
| Qaytaradigan qiymat turi | Hech narsa | Value | `(key, value)` tuple |