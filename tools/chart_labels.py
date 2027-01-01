"""Подписи на графиках сайта на трёх языках.

График рисуется один раз, по-русски. ``save`` кладёт рядом копии с переведёнными
подписями: ``ema.png``, ``ema.en.png``, ``ema.uz.png``. Сайт (mkdocs-static-i18n)
и книги сами берут файл своего языка. Термины те же, что в тексте страниц.
"""

from __future__ import annotations

import re
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.text import Text

CYRILLIC = re.compile("[А-Яа-яЁё]")

# Русская подпись или её кусок → английский, узбекский.
LABELS = {
    "Анатомия японской свечи": ("Candlestick anatomy", "Yapon shami anatomiyasi"),
    "Бычья\n(зелёная)": ("Bullish\n(green)", "Buqali\n(yashil)"),
    "Медвежья\n(красная)": ("Bearish\n(red)", "Ayiqli\n(qizil)"),
    "Верхняя\nтень": ("Upper\nshadow", "Yuqori\nsoya"),
    "Нижняя\nтень": ("Lower\nshadow", "Pastki\nsoya"),
    "Открытие": ("Open", "Ochilish"),
    "Закрытие": ("Close", "Yopilish"),
    "Цена EUR/USD": ("EUR/USD price", "EUR/USD narxi"),
    "Цена": ("Price", "Narx"),
    "Свечи": ("Candles", "Shamlar"),
    "Базовые свечные паттерны": (
        "Basic candlestick patterns",
        "Asosiy sham patternlari",
    ),
    "Молот\n(разворот вверх)": ("Hammer\n(reversal up)", "Bolg'a\n(yuqoriga burilish)"),
    "Поглощение\n(бычье)": ("Engulfing\n(bullish)", "Qamrab olish\n(buqali)"),
    "Доджи\n(неопределённость)": ("Doji\n(uncertainty)", "Doji\n(noaniqlik)"),
    "Падающая звезда\n(разворот вниз)": (
        "Shooting star\n(reversal down)",
        "Tushuvchi yulduz\n(pastga burilish)",
    ),
    "Восходящий тренд\n": ("Uptrend\n", "Yuqoriga trend\n"),
    "Нисходящий тренд\n": ("Downtrend\n", "Pastga trend\n"),
    "Боковик / флэт\n(нет тренда)": (
        "Sideways / range\n(no trend)",
        "Yonma-yon harakat / flat\n(trend yo'q)",
    ),
    "Линия поддержки": ("Support line", "Qo'llab-quvvatlash chizig'i"),
    "Линия сопротивления": ("Resistance line", "Qarshilik chizig'i"),
    "Уровни поддержки и сопротивления": (
        "Support and resistance levels",
        "Qo'llab-quvvatlash va qarshilik darajalari",
    ),
    "Сопротивление": ("Resistance", "Qarshilik"),
    "Поддержка (растёт)": ("Support (rising)", "Qo'llab-quvvatlash (o'smoqda)"),
    "Поддержка": ("Support", "Qo'llab-quvvatlash"),
    "Скользящие средние EMA 50 и EMA 200": (
        "Moving averages EMA 50 and EMA 200",
        "Harakatlanuvchi o'rtachalar: EMA 50 va EMA 200",
    ),
    "индикатор перекупленности/перепроданности": (
        "overbought/oversold indicator",
        "ortiqcha sotib olish va sotish indikatori",
    ),
    "перекупленность": ("overbought", "ortiqcha sotib olingan"),
    "перепроданность": ("oversold", "ortiqcha sotilgan"),
    "Сигнальная": ("Signal", "Signal chizig'i"),
    "Гистограмма": ("Histogram", "Gistogramma"),
    "Верхняя полоса": ("Upper band", "Yuqori tasma"),
    "Нижняя полоса": ("Lower band", "Pastki tasma"),
    "Линия шеи": ("Neckline", "Bo'yin chizig'i"),
    "Левое\nплечо": ("Left\nshoulder", "Chap\nyelka"),
    "Правое\nплечо": ("Right\nshoulder", "O'ng\nyelka"),
    "Голова и плечи\n(разворот вниз)": (
        "Head and shoulders\n(reversal down)",
        "Bosh va yelkalar\n(pastga burilish)",
    ),
    "Голова": ("Head", "Bosh"),
    "Восходящий треугольник\n(чаще пробой вверх)": (
        "Ascending triangle\n(more often breaks up)",
        "Yuqoriga uchburchak\n(ko'pincha yuqoriga yorib o'tadi)",
    ),
    "Двойная вершина\n(разворот вниз)": (
        "Double top\n(reversal down)",
        "Ikki cho'qqi\n(pastga burilish)",
    ),
    "Вершина": ("Top", "Cho'qqi"),
    "Вход": ("Entry", "Kirish"),
    "риск": ("risk", "xavf"),
    "цель": ("target", "maqsad"),
    "пипсов": ("pips", "pips"),
    "пипса": ("pips", "pips"),
    "Откат к EMA50\n+ молот\n→ ВХОД LONG": (
        "Pullback to EMA50\n+ hammer\n→ ENTER LONG",
        "EMA50 ga qaytish\n+ bolg'a\n→ LONG KIRISH",
    ),
    "Учебный пример сигнала: откат к EMA50 по тренду": (
        "Teaching example: a pullback to EMA50 with the trend",
        "O'quv misoli: trend bo'yicha EMA50 ga qaytish",
    ),
    "РЕАЛЬНЫЕ данные EUR/USD H1": (
        "REAL EUR/USD H1 data",
        "HAQIQIY EUR/USD H1 ma'lumotlari",
    ),
    "(последние 200 свечей)": ("(last 200 candles)", "(oxirgi 200 sham)"),
    "Номер сделки": ("Trade number", "Savdo raqami"),
    "Кумулятивный результат": ("Cumulative result", "Jamlangan natija"),
    "Equity curves всех 8 пар — РЕАЛЬНЫЕ данные за ~2 года": (
        "Equity curves of all 8 pairs — about 2 years of REAL data",
        "Barcha 8 juftlikning equity egri chiziqlari — ~2 yillik HAQIQIY ma'lumot",
    ),
    "Жёсткая правда о бэктесте на одной паре vs. multi-pair": (
        "The hard truth: one-pair backtest vs. multi-pair",
        "Achchiq haqiqat: bitta juftlikdagi bektest va multi-pair",
    ),
    "СИГНАЛ": ("SIGNAL", "SIGNAL"),
    "РЕАЛЬНЫЙ сигнал EMA50 pullback на EUR/USD H1": (
        "A REAL EMA50 pullback signal on EUR/USD H1",
        "EUR/USD H1 dagi HAQIQIY EMA50 pullback signali",
    ),
}
LANGS = ("en", "uz")


def translate(text: str, lang: str) -> str:
    """Переводит подпись. Длинные куски вперёд: «Поддержка (растёт)» до «Поддержка»."""
    for ru in sorted(LABELS, key=len, reverse=True):
        text = text.replace(ru, LABELS[ru][LANGS.index(lang)])
    if CYRILLIC.search(text):
        raise ValueError(f"нет перевода подписи на {lang}: {text!r}")
    return text


def save(path: Path, **options: object) -> None:
    """Сохраняет текущий график на трёх языках и закрывает его."""
    fig = plt.gcf()
    fig.tight_layout()
    fig.savefig(path, dpi=130, **options)
    russian = [
        (text, text.get_text())
        for text in fig.findobj(Text)
        if CYRILLIC.search(text.get_text())
    ]
    for lang in LANGS:
        for text, ru in russian:
            text.set_text(translate(ru, lang))
        fig.tight_layout()
        fig.savefig(path.with_suffix(f".{lang}{path.suffix}"), dpi=130, **options)
    plt.close(fig)
