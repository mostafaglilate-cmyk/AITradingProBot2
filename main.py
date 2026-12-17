import os
import requests
import pandas as pd

TOKEN = os.getenv("BOT_TOKEN")

def analyze(prices):
    df = pd.DataFrame(prices)
    df["EMA9"] = df["close"].ewm(span=9).mean()
    df["EMA21"] = df["close"].ewm(span=21).mean()

    delta = df["close"].diff()
    gain = delta.clip(lower=0).rolling(14).mean()
    loss = -delta.clip(upper=0).rolling(14).mean()
    rs = gain / loss
    df["RSI"] = 100 - (100 / (1 + rs))

    last = df.iloc[-1]

    if last["EMA9"] > last["EMA21"] and last["RSI"] > 50:
        return "📈 صعود"
    elif last["EMA9"] < last["EMA21"] and last["RSI"] < 50:
        return "📉 هبوط"
    return "⏳ لا توجد إشارة واضحة"

print("Bot analysis ready")
