#!/usr/bin/env python3
"""
Streamlit-приложение для интерактивного бэктеста.

Запуск:
  pip install -e ".[web]"
  streamlit run advanced/streamlit_app.py --server.address localhost

Откроется веб-страница со слайдерами:
  - Выбрать параметры стратегии
  - Запустить бэктест
  - Увидеть статистику и equity curve в реальном времени
"""
from __future__ import annotations

import sys
from pathlib import Path

try:
    import streamlit as st
except ImportError:
    print('Установи: pip install -e ".[web]"')
    sys.exit(1)

import numpy as np
import pandas as pd
import plotly.graph_objects as go

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "bot"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from backtest import simulate, stats  # noqa: E402
from strategy import detect_signals, prepare_dataframe  # noqa: E402
from strategies import breakout, mean_reversion, three_soldiers  # noqa: E402

st.set_page_config(page_title="Forex Backtest", page_icon="📊", layout="wide")
st.title("📊 Forex Backtest Dashboard")
st.caption("Интерактивный бэктест стратегий — изменяй параметры, "
           "смотри результат в реальном времени")


# === Сайдбар с параметрами ===
with st.sidebar:
    st.header("⚙️ Параметры")
    strategy_name = st.selectbox(
        "Стратегия",
        ["EMA50 Pullback", "Mean Reversion", "Breakout", "Three Soldiers"],
    )
    bars = st.slider("Свечей в выборке", 500, 5000, 2000, 100)
    rr = st.slider("R:R", 1.0, 5.0, 2.0, 0.1)
    seed = st.number_input("Random seed", 0, 9999, 42)
    risk = st.slider("Риск на сделку (%)", 0.1, 1.0, 0.5, 0.1)


# === Генерация данных ===
@st.cache_data
def generate_data(bars: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    times = pd.date_range("2025-01-01", periods=bars, freq="h")
    closes = [1.08]
    for i in range(bars - 1):
        phase = (i % 1500) / 1500
        if phase < 0.35:
            drift = 0.0002
        elif phase < 0.55:
            drift = 0.0
        elif phase < 0.85:
            drift = -0.00015
        else:
            drift = 0.0
        closes.append(closes[-1] + rng.normal(drift, 0.001))
    closes = np.array(closes)
    gaps = rng.normal(0, 0.0001, bars - 1)  # без них поглощение невозможно
    opens = np.concatenate([[closes[0]], closes[:-1] + gaps])
    highs = np.maximum(opens, closes) + rng.uniform(0.0001, 0.001, bars)
    lows = np.minimum(opens, closes) - rng.uniform(0.0001, 0.001, bars)
    return pd.DataFrame({
        "open": opens, "high": highs, "low": lows, "close": closes,
    }, index=times)


df = generate_data(bars, seed)


# === Запуск стратегии ===
@st.cache_data
def run_strategy(bars: int, seed: int, strategy: str, rr_val: float) -> list:
    """Ключ кэша — все настройки по отдельности, а не их сумма."""
    df = generate_data(bars, seed)
    if strategy == "EMA50 Pullback":
        return detect_signals(prepare_dataframe(df), rr=rr_val)
    elif strategy == "Mean Reversion":
        return mean_reversion.detect(df, rr=rr_val)
    elif strategy == "Breakout":
        return breakout.detect(df, rr=rr_val)
    elif strategy == "Three Soldiers":
        return three_soldiers.detect(df, rr=rr_val)
    return []


signals = run_strategy(bars, seed, strategy_name, rr)


trades = simulate(df, signals)
numbers = stats(trades)

# === Метрики ===
col1, col2, col3, col4 = st.columns(4)
col1.metric("Сделок", len(trades))
if trades:
    total_r = numbers["total_r"]
    col2.metric("Win rate", f"{numbers['win_rate']:.1%}")
    col3.metric("Profit Factor", f"{numbers['profit_factor']:.2f}")
    col4.metric("Итого", f"{total_r:+.1f}R", f"{total_r * risk:+.2f}%")
else:
    col2.metric("Win rate", "—")
    col3.metric("Profit Factor", "—")
    col4.metric("Итого", "—")


# === Equity curve ===
st.subheader("📈 Equity curve")
if trades:
    cum = np.cumsum([t.pnl_r for t in trades])
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=list(range(len(cum))), y=cum,
        mode="lines", name="Equity",
        line=dict(color="#3b82f6", width=2.5),
        fill="tozeroy", fillcolor="rgba(59,130,246,0.1)",
    ))
    fig.add_hline(y=0, line_dash="dash", line_color="black")
    fig.update_layout(
        height=400,
        xaxis_title="Номер сделки",
        yaxis_title="Кумулятивный результат (R)",
        showlegend=False,
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Сделок нет — измени параметры")


# === Таблица сделок ===
st.subheader("📋 Сделки")
if trades:
    trades_df = pd.DataFrame(trades)
    trades_df["pnl_r"] = trades_df["pnl_r"].round(2)
    st.dataframe(trades_df.tail(50), use_container_width=True)


# === Ценовой график ===
st.subheader("📊 Ценовой график с сигналами")
fig = go.Figure()
fig.add_trace(go.Candlestick(
    x=df.index, open=df["open"], high=df["high"],
    low=df["low"], close=df["close"],
    name="Price",
))
# Маркеры сигналов
for s in signals[-50:]:
    direction = s.direction.value if hasattr(s.direction, "value") else s.direction
    color = "green" if direction == "long" else "red"
    fig.add_annotation(
        x=s.timestamp, y=s.entry,
        text="▲" if direction == "long" else "▼",
        showarrow=False, font=dict(size=14, color=color),
    )
fig.update_layout(height=500, xaxis_rangeslider_visible=False)
st.plotly_chart(fig, use_container_width=True)

st.caption(
    "Данные синтетические — для иллюстрации работы стратегии. "
    "Изменяй параметры в сайдбаре, чтобы увидеть, как меняется результат."
)
