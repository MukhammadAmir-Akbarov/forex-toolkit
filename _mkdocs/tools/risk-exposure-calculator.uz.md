---
widgets: [_pip-math, risk-exposure]
---

# Umumiy risk kalkulyatori

Bitta pozitsiya xavfsiz ko'rinishi mumkin, ammo bir nechta savdo bir xil valyuta
stavkasini takrorlaydi. Kalkulyator umumiy limitni taqsimlaydi, har bir pozitsiya
lotini va ularning birgalikdagi riskini baholaydi.

!!! warning "Live korrelyatsiya emas"
    Korrelyatsiya jadvali statik va rejani stress-test qilish uchun. Joriy bozor
    hamda yangiliklarni alohida tekshiring.

<div id="risk-exposure-widget" class="fx-tool"></div>

## Natijani o'qish

- **Nominal risk** barcha stop risklarining yig'indisi.
- **Korrelyatsion baho** long/short yo'nalishi bilan kovariatsion taxmin.
- **Ekspozitsiya** portfelda takrorlangan valyutalarni ko'rsatadi.
- Lot stop va pip qiymatidan hisoblanadi; broker spetsifikatsiyasini tekshiring.

[Savdodan oldingi ekran →](trade-desk.md)
