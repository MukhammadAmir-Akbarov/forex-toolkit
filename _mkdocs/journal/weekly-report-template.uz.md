# 📅 Haftalik hisobot shabloni

!!! abstract "Haqiqiy amaliyotdan"
    Bu shablon professional treyder hamjamiyatining 2 yillik amaliyotidan olingan. Format yuzlab haftalar davomida ommaviy hisobot berish orqali sinovdan o'tgan.

    **Maqsad:** «savdolar bilan maqtanish» emas, balki **o'z statistikangizni ko'rish** va strategiyani tuzatish.

---

## 📋 Hisobot shabloni

Har yakshanba kunda jurnalga ko'chirib to'ldiring:

```markdown
📊 HAFTALIK HISOBOT #__

🗓 Hafta: __.__-__.__.20__

---

🗓 DUSHANBA - __.__:
 1. PAIR buy/sell ___ pips ✅/❌  (qo'shimcha: lot, news, BE)
 2. PAIR buy/sell ___ pips ✅/❌
 3. ...

🗓 SESHANBA - __.__:
 1. ...

🗓 CHORSHANBA - __.__:
 1. ...

🗓 PAYSHANBA - __.__:
 1. ...

🗓 JUMA - __.__:
 1. ...

---

📈 HAFTA STATISTIKASI:

Jami savdolar: ___
✅ Foydali: ___ (___ %)
❌ Zararli: ___ (___ %)
⚪ Zararsizlikda (BE): ___

📊 Win Rate: ___ %
📊 O'rtacha RR: ___
📊 Profit Factor: ___

💰 Total Win pips: +____
💰 Total Loss pips: -____
💰 Net Result: ____  pips

💵 Depozit:
 Haftaning boshi: $____
 Haftaning oxiri: $____
 Hafta uchun ROI: ____%

---

🎯 HAFTA INSAYTLARI:

✅ Nima ishladi:
 - ___
 - ___

❌ Nima ISHLAMADI:
 - ___
 - ___

📝 Men buzgan Trading Plan qoidalari:
 - ___ (marta/yo'q)

📝 Keyingi haftaga rejam:
 - ___
```

---

## 🎯 To'ldirilgan hisobot namunasi (amaliyotdan)

```
📊 HAFTALIK HISOBOT #12

🗓 Hafta: 17.06-21.06.2024

---

🗓 DUSHANBA - 17.06:
 1. XAUUSD sell -50 pips ❌ (stop)
 2. XAUUSD sell +160 pips ✅ (3x lot, qo'shimcha kirish)
 3. XAUUSD sell +135 pips ✅

🗓 SESHANBA - 18.06:
 4. XAUUSD sell +110 pips ✅
 5. XAUUSD sell +100 pips ✅

🗓 CHORSHANBA - 19.06:
 6. XAUUSD buy +250 pips ✅ (Tp to 2350)

🗓 PAYSHANBA - 20.06:
 7. XAUUSD buy +180 pips ✅
 8. XAUUSD sell +50 pips ✅

🗓 JUMA - 21.06:
 9. XAUUSD sell +75 pips ✅
 10. XAUUSD buy -50 pips ❌
 11. XAUUSD sell +50 pips ✅ (5x lot)
 12. XAUUSD buy -50 pips ❌
 13. XAUUSD buy +65 pips ✅
 14. XAUUSD buy +50 pips ✅
 15. XAUUSD buy +35 pips ✅
 16. XAUUSD sell +120 pips ✅
 17. XAUUSD sell +160 pips ✅
 18. XAUUSD sell +200 pips ✅

---

📈 HAFTA STATISTIKASI:

Jami savdolar: 18
✅ Foydali: 15 (83%)
❌ Zararli: 3 (17%)

📊 Win Rate: 83%
📊 O'rtacha RR: 2.3 (116 / 50)
📊 Profit Factor: 11.6 (1740 / 150)

💰 Total Win pips: +1740
💰 Total Loss pips: -150
💰 Net Result: +1590 pips

💵 Depozit:
 Haftaning boshi: $1000
 Haftaning oxiri: $1211
 Hafta uchun ROI: +21%

---

🎯 HAFTA INSAYTLARI:

✅ Nima ishladi:
 - Chorshanba kuni oltinda kuchli trend — uzoq pozitsiya 250 pips berdi
 - Juma: ikkinchi stopdan keyin tanaffus qildim va rejaga qaytdim

❌ Nima ISHLAMADI:
 - Dushanbada juda erta kirdim, London ochilishidan oldin
 - Jumada uchta savdoda 2 ta stop — hissiyotga berildim, trend kuchini e'tiborsiz qoldirdim

📝 Men buzgan Trading Plan qoidalari:
 - 1 marta: struktura tasdiqlanmasdan savdo ochdim (ikkinchi juma savdosi)
 - 2 marta: lotni 3 va 5 barobar oshirdim. Xavf 0.5% o'rniga 1.5% va 2.5% bo'ldi.
   Ikkala savdo ham foydali chiqdi — bu mahorat emas, omad

📝 Keyingi haftaga rejam:
 - Dushanbada London ochilguncha kirmaslik (08:00 UTC = Toshkentda 13:00, yozda bir soat oldin)
 - Bir kunda 2 ta stop bo'lsa — kamida 4 soat tanaffus
 - Lot faqat kalkulyator bo'yicha: xavf 0.5%, eng ko'pi 1%
```

!!! warning "+21% ga emas, hisobotning shakliga qarang"
    Bu yerda asosiy lot 0.01: oltinda bir pips $0.10, 50 pipslik stop $5, ya'ni
    $1000 ning 0.5% i. Bunday hafta kamdan-kam bo'ladi, 18 ta savdo esa hech narsani
    isbotlamaydi. Bir haftada Profit Factor 3 dan yuqori chiqsa, lotni oshirmang,
    yozuvlarni qayta tekshiring. 3x va 5x lotli savdolarni takrorlamang: xavf 1% dan yuqori.

---

## 📊 Statistikada nima hisoblanadi

### Win Rate

```
Win Rate = Foydali / (Foydali + Zararli) × 100%
```

**Zararsizlikdagi (BE) savdolar na foydali, na zararli hisoblanadi.** Ular neytral.

Masalan, 10 ta savdo: 4 tasi foydali, 4 tasi zararli, 2 tasi bezararlikda. Win Rate = 4 / (4 + 4) = 50%, 40% emas.

### Profit Factor

```
Profit Factor = Foyda yig'indisi / Zarar yig'indisi (mutlaq qiymatda)
```

| Profit Factor | Ma'nosi |
|---|---|
| < 1.0 | Strategiya zararli |
| 1.0 - 1.3 | Zaif, chegarada |
| **1.3 - 2.0** | **Yaxshi** |
| 2.0 - 3.0 | A'lo |
| > 3.0 | Shubhali — hisob-kitob halolligini tekshiring |

### O'rtacha RR

```
O'rtacha RR = O'rtacha foydali savdo hajmi / O'rtacha zararli savdo hajmi
```

Masalan, o'rtacha 80 pips yutib, 40 pips yutqazsangiz — o'rtacha RR = 2.0.

---

## 🔄 Har yakshanba nima qilish kerak

1. **Jurnalni ochish** (`tools/journal_cli.py list` yoki Excel)
2. **Yuqoridagi shablonni ko'chirish** yangi `journal/personal-week-NN.md` fayliga (`personal-…` fayllar Git'ga tushmaydi)
3. **Barcha savdolarni to'ldirish** dushanbadan jumaga qadar
4. **Statistikani hisoblash** (yoki `tools/journal_analyzer.py` ni ishga tushirish)
5. **Insaytlarni yozish** — nima ishladi, nima ishlamadi
6. **Insaytlar asosida keyingi hafta rejasini tuzish**

!!! tip "Yakshanba hisoboti rituali"
    Buni har yakshanba **bir xil vaqtda** qiling (masalan, 18:00). Bu odat va intizom yaratadi.

    Hisobotsiz bir xil xatolarni 6 oy davomida sezmasdan takrorlaysiz.

---

## 📈 Yordamchi skript

Loyihada jurnal tahlili uchun tayyor CLI mavjud:

```bash
# Oxirgi 20 ta savdo
.venv/bin/python tools/journal_cli.py list

# Savdolar statistikasi
.venv/bin/python tools/journal_analyzer.py

# Butun jurnal bo'yicha HTML-panel
.venv/bin/python tools/journal_dashboard.py

# HTML formatida oylik hisobot
.venv/bin/python journal/monthly_report.py --month 2026-05
```

---

## ⚠️ Hisobot yuritishdagi asosiy xatolar

### ❌ «Men shunday ham eslayman»

3 oydan so'ng chorshanba kuni o'sha savdoni nima uchun ochanganingizni **eslay olmaysiz**. Va bir xil xatoni takrorlaysiz.

### ❌ Faqat foydali savdolarni yozish

Eng qimmatli ma'lumotlar — **zararli savdolarda**. Ularni yashirmang.

### ❌ Zararsizlikdagi savdolarni hisoblamaslik

Zararsizlikdagi savdo — bu **ham ish** (setup topdingiz, kirdingiz, himoya qildingiz, kutdingiz). Ularni umumiy sonda hisoblang, lekin Win Rate'ga kiritmaslik kerak.

### ❌ Haftalarni o'tkazib yuborish

Bitta o'tkazib yuborilgan hafta = tahlildagi uzilish. «Zaif hafta, kam savdo qildim» degan qisqa hisobot hech narsadan yaxshi.

---

## 💬 Amaliyotchi iqtibosi

!!! quote
    *«Жами 24 та сигнал бўлди, 3 таси минус, 21 таси плус. Соф профит +1155 пипс. Муҳими бу хафтанинг хар бир куни фойдада ёпилди.»*

    **Tarjima:** «Jami 24 ta signal bo'ldi, 3 tasi minus, 21 tasi plus. Sof profit +1155 pips. Muhimi — bu haftaning har bir kuni foydada yopildi.»

G'oya: faqat yakuniga emas, balki **natijalarning bir tekisligiga** ham qarang. Agar 1 kun barcha foydani bergan bo'lsa — bu omad, strategiya emas.

---

## 🔗 Keyingi o'qish uchun

- [Trading Plan shabloni](../extras/trading-plan-template.md) — hisobotlar asosi sifatida shaxsiy reja
- [WinRate × RR kalkulyatori](../tools/winrate-rr-calculator.md) — matematikangizni tekshiring
- [Mistakes log](mistakes-log.md) — xatolar jurnali
- [Trading Journal shabloni](trading-journal-template.md) — asosiy savdolar jurnali
- [Jurnal analizatori](../tools/README.md) — avtomatlashtirilgan tahlil
