# Bot — signal detektori va bektest

> **⚠️ MUHIM: bu JONLI savdo boti EMAS.**
>
> Bu kod brokerga ulanmaydi va haqiqiy orderlar ochmaydi. Bu quyidagilar uchun **o'quv vositasi**:
> - Strategiyaning kodda qanday ifodalanishini tushunish
> - Strategiyani tarixiy ma'lumotlarda ishlatish (bektest)
> - Statistikani hisoblash: win rate, profit factor, expectancy, drawdown
>
> Haqiqiy hisobga biror narsa ulashdan oldin, kamida quyidagilar kerak: demo savdoda bir yil tajriba, broker API ni tushunish, xatolarni qayta ishlash, buglardan himoya, risk cheklashlari, testlar.

## Ichida nima bor

| Fayl | Maqsad |
|---|---|
| [`strategy.py`](https://github.com/MukhammadAmir-Akbarov/forex-toolkit/blob/main/bot/strategy.py) | Strategiya logikasi: indikatorlar, patternlar, signal detektori |
| [`backtest.py`](https://github.com/MukhammadAmir-Akbarov/forex-toolkit/blob/main/bot/backtest.py) | Ma'lumotlarni yuklash, bitimlarni simulyatsiya qilish, statistika, equity curve |

## Ishga tushirish

Loyiha hali kompyuteringizda yo'qmi? [Uni yuklab oling va kutubxonalarni o'rnating](../КАК-ПОЛЬЗОВАТЬСЯ.md) — 5-bo'lim, bir marta qilinadi. Windows'da `.venv/bin/python` o'rniga `.venv\Scripts\python` yozing.

```bash
# Loyiha papkasidan
.venv/bin/python bot/backtest.py

# Bitimlar ro'yxati va grafik saqlash bilan
.venv/bin/python bot/backtest.py --out my-curve.png --trades-csv my-trades.csv

# Haqiqiy tarixda: avval shamlarni yuklab oling, keyin ishga tushiring
.venv/bin/python advanced/data_downloader.py --symbol EURUSD --interval 1h --years 2
.venv/bin/python bot/backtest.py --csv data/EURUSD_1h.csv

# 2 pips spred bilan
.venv/bin/python bot/backtest.py --spread-pips 2

# Boshqa R:R bilan
.venv/bin/python bot/backtest.py --rr 3.0
```

## Natija nima anglatadi

```
Jami bitimlar:        21
Foydali:              12
Zararli:              9
Win rate:             57.1%
O'rtacha win:         +1.96R
O'rtacha loss:        −1.00R
Profit Factor:        2.61
Expectancy:           +0.69R / bitim
Jami:                 +14.52R
Maks. drawdown:       2.00R
```

⚠️ Raqamlar chiroyli, chunki bu yerdagi shamlar **o'ylab topilgan** va spred ayirilmagan. Haqiqiy tarixda xuddi shu strategiya deyarli foyda bermaydi — [haqiqiy tahlilga](../docs/real-analysis.md) qarang.

- **R** — risk birligi (1R = sizning stop). +2R demak «riskingizdan 2 barobar ko'p oldingiz».
- **Win rate 57.1%** — foydali bitimlar ulushi.
- **Profit Factor 2.61** — har $1 zararga $2.61 foyda to'g'ri keladi. Yaxshi.
- **Expectancy +0.69R** — shu sinovdagi **bitta** bitimning o'rtacha natijasi.
- **Max drawdown 2.00R** — maksimal cho'kish: cho'qqidan eng chuqur pasayish.

## Equity curve

Ishga tushirilgandan so'ng loyiha papkasida umumiy natija chizilgan `equity-curve.png`
fayli paydo bo'ladi (boshqa joyni `--out` bilan ko'rsating). Bu yerda rasm ataylab
yo'q: egri chiziq sizning ma'lumotlaringiz bo'yicha hisoblanadi va repozitoriyga
qo'shilmaydi — birovnikiga emas, o'zingiznikiga qarang.

Yaxshi equity curve **chapdan pastdan o'ngga yuqoriga, nazorat qilinadigan cho'kishlar bilan boradi**. Keskin tushishlar, nol yoki salbiy dinamika — strategiya ishlamayotganining belgisi.

## Bu bot nima QILMAYDI (ataylab)

- ❌ MetaTrader / cTrader / broker API ga ulanmaydi
- ❌ Haqiqiy orderlar ochmaydi
- ❌ Komissiya, slippage va svoplarni hisobga olmaydi (soddalashtirilgan). Spredni faqat `--spread-pips` berilsa ayiradi
- ❌ Ko'p vaqt oralig'i tahlilini ishlatmaydi (soddalashtirilgan — joriy TF da EMA200 ishlatadi)
- ❌ Yangiliklar filtri yo'q

Bu cheklovlar muhim: **hisobdagi haqiqiy natija har doim bektest dan yomonroq bo'ladi**. Buni hisobga oling.

## Bektest ni halol «yaxshilash» usullari

1. **Parametrlarni moslashtirmang**. Agar siz RSI chegaralarini ideal grafik chiqmaguncha aylantirsangiz — bu **overfitting**, haqiqatda ishlamaydi.
2. **In-sample / out-of-sample**: bir yarmi ma'lumotlarda sozlang, ikkinchisida tekshiring.
3. **Walk-forward**: ketma-ket tarix oynalarida test qiling, bittasida emas.
4. **Spredni hisobga oling**: `--spread-pips 2` bilan ishga tushiring — bektester uni har bir bitimdan ayiradi.
5. **Demoda haqiqiy win rate odatda bektest dan 5–10% past bo'ladi** — psixologiya va ijro sababli.

## O'z ma'lumotlaringiz uchun CSV formati

Faylni `data/` papkasiga qo'ying va yo'lini `--csv` ga bering, masalan `--csv data/my-data.csv`.

Tarixiy ma'lumotlarni bepul yuklab olish mumkin:
- [Dukascopy Historical Data](https://www.dukascopy.com/swiss/english/marketwatch/historical/)
- MT5 terminalida: F2 → CSV ga eksport qiling
- TradingView: o'ng panel → Ma'lumotlarni eksport qilish (Pro obuna uchun)

Kutilayotgan ustunlar:

```csv
datetime,open,high,low,close
2026-01-01 00:00:00,1.08500,1.08620,1.08480,1.08590
2026-01-01 01:00:00,1.08590,1.08650,1.08550,1.08610
...
```

## Bu skriptdan haqiqiy botga yo'l

**Bu uzun yo'l.** Agar qachondir hal qilsangiz:

1. **Kamida 6–12 oy** xuddi shu strategiya bilan demoda qo'lda savdo. Qo'lda plus bermasa — algoritm ham saqlamaydi.
2. **Broker API ni o'rganing**: MetaTrader 5 ning Python paketi bor [`MetaTrader5`](https://pypi.org/project/MetaTrader5/) — lekin faqat Windows da ishlaydi.
3. **Avval** kamida 3 oy **faqat demoda** bot orqali savdo qiling.
4. **Faqat demo-botda barqaror musbat savdodan so'ng** — minimal depozit bilan haqiqiy hisob.
5. **Hech qachon** botni nazoaratsiz qoldirmang. Xatoliklar, MT5 yangilanishlari, koddagi buglar — bularning barchasi depozitni bir soatda yiqitishi mumkin.

## Disclaimer

O'quv kodi. Joriy holatda haqiqiy hisoblarda ishlatmang. Bektest ning o'tgan statistikasi kelajakdagi natijalarni kafolatlamaydi. Kod muallifi uning asosida qabul qilingan qarorlar uchun javobgar emas.

---

[← Asosiy qo'llanmaga qaytish](../forex-guide.md)
