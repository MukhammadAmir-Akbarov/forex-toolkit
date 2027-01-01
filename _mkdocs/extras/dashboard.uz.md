---
widgets: [_ics, _share-card, dashboard]
---

# 🧭 O'quvchi kabineti

!!! abstract "Bu sahifa nima uchun kerak"
    Kabinet o'quv yo'lingizni bitta joyga jamlaydi: o'qilgan darslar, yakuniy
    imtihon, Replay mashqi va veb-jurnal. Hammasi **faqat brauzeringizda**
    (`localStorage`) saqlanadi va serverga yuborilmaydi.

!!! warning "Ta'lim materiali, moliyaviy maslahat emas"
    Kabinet keyingi o'quv qadamini tanlashga yordam beradi. U real pul bilan
    tayyorlikni baholamaydi va foyda kafolatlamaydi.

<div id="student-dashboard" class="student-dashboard">
  <p>Kabinet yuklanmoqda...</p>
</div>

## Qanday foydalanish

1. Sahifalarni **O'qildi deb belgilash** tugmasi bilan belgilang.
2. Yakuniy imtihonni kamida 80% natija bilan topshiring.
3. Replay mashqida bir nechta epizod bajaring.
4. Intizom va natijani ko'rish uchun veb-jurnalga CSV yuklang.
5. Bu yerga qayting: kabinet keyingi qadamni tavsiya qiladi.

## Telefon taqvimidagi eslatmalar

Sayt telefoningizni uyg'ota olmaydi, taqvim esa uyg'ota oladi. Tugmani bosing va yuklangan faylni oching: hodisa eslatmasi bilan qo'shiladi.

<div class="fx-tool-actions">
  <button type="button" class="calc-button" data-ics="cards">📅 Kartochkalar: har kuni 20:00 da</button>
  <button type="button" class="calc-button" data-ics="week">📅 Hafta tahlili: seshanba, 19:00</button>
</div>

Vaqtni taqvimning o'zida o'zgartirasiz, keraksiz hodisani ham o'sha yerda o'chirasiz. Soliq muddatlari — [soliq kalkulyatori](../uz/tax-calculator.md#nima-deklaratsiya-qilish-kerak) sahifasida.

## Zaxira nusxasi va telefonga ko'chirish

**JSON eksport** to'liq jurnal, savdo rejalari va qoralamalar, strategiya
versiyalari, mashqlar navbati, risk limitlari, sahifalar progressi, imtihon,
Replay, barcha 104 flesha-karta, viktorina natijalari va asbob sozlamalarini
saqlaydi. Import avval backup tarkibi va versiyasini ko'rsatadi;
tasdiqlamaguningizcha hech narsa almashtirilmaydi.

**Boshqa qurilmaga ko'chirish:** JSON'ni eksport qiling, faylni o'zingizga
yuboring (masalan, Telegram «Saqlangan xabarlar») va ikkinchi qurilmadagi
kabinetda import qiling — butun progress to'liq ko'chadi.

Kabinet oxirgi backup sanasini ko'rsatadi va 30 kundan keyin eslatadi. Shuningdek
u xotira holatini ko'rsatadi va brauzerdan doimiy saqlashni so'rashi mumkin;
yakuniy qarorni brauzer qabul qiladi.
