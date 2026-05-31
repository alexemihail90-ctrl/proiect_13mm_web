import streamlit as st
import pandas as pd
import requests
from datetime import datetime, timedelta

POLYGON_KEY = "gkdKtSMlZmzVMuAhPJDmSzQhs2YW2CCe"

# Import all 13 move classifiers
from move_1 import classify_move as m1
from move_2 import classify_move as m2
from move_3 import classify_move as m3
from move_4 import classify_move as m4
from move_5 import classify_move as m5
from move_6 import classify_move as m6
from move_7 import classify_move as m7
from move_8 import classify_move as m8
from move_9 import classify_move as m9
from move_10 import classify_move as m10
from move_11 import classify_move as m11
from move_12 import classify_move as m12
from move_13 import classify_move as m13

MOVES = [m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12, m13]

def classify_day(df_day):
    for classify in MOVES:
        move, reason = classify(df_day)
        if move is not None:
            return move, reason
    return 5, "Mixed / default chop (Move 5)"

def calculate_probability(move, change, chop):
    score = 50
    if move in [1, 3, 11, 13]:
        score += 30
    if abs(change) > 1.0:
        score += 15
    if chop < 0.55:
        score += 15
    return min(95, max(30, score))

def fetch_data(ticker, days=2):
    end = datetime.now().strftime("%Y-%m-%d")
    start = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
    url = f"https://api.polygon.io/v2/aggs/ticker/{ticker}/range/5/minute/{start}/{end}?apiKey={POLYGON_KEY}&limit=50000"
    r = requests.get(url)
    if r.status_code != 200:
        return None
    data = r.json().get("results", [])
    df = pd.DataFrame(data)
    df['timestamp'] = pd.to_datetime(df['t'], unit='ms')
    df = df.rename(columns={'o':'open', 'h':'high', 'l':'low', 'c':'close', 'v':'volume'})
    return df

def run_close_report():
    st.info("Analyzing yesterday's close...")
    
    stocks = ["NVDA","AAPL","MSFT","AMZN","GOOGL","META","TSLA","AVGO","COST","ADBE","CRM","NFLX","AMD","INTU","ORCL","PANW","MSTR","PLTR","NOW","ISRG","LLY","V","MA","JPM","UNH","HD","TMUS","QCOM","AMAT","PDD","BKNG","ASML","MRK","ABBV","JNJ","PG","KO","PEP","MCD","SBUX","DIS","CMG","ABT","DHR","CAT","GE","RTX","HON","UNP","UPS","BA","SPGI","BLK","GS","MS","AXP","C","SCHW","T","VZ"]
    
    results = []
    yesterday = datetime.now().date() - timedelta(days=1)
    
    progress_bar = st.progress(0)
    
    for i, ticker in enumerate(stocks):
        df = fetch_data(ticker, days=2)
        if df is None or len(df) < 50:
            progress_bar.progress((i + 1) / len(stocks))
            continue
            
        day_df = df[df['timestamp'].dt.date == yesterday]
        if len(day_df) > 0:
            move, reason = classify_day(day_df)
            change = (day_df['close'].iloc[-1] - day_df['close'].iloc[0]) / day_df['close'].iloc[0] * 100
            chop = day_df['close'].diff().abs().mean() / (day_df['high'].max() - day_df['low'].min() + 1e-6)
            probability = calculate_probability(move, change, chop)

            results.append({
                "Ticker": ticker,
                "Move": move,
                "Reason": reason,
                "Change %": round(change, 2),
                "Chop": round(chop, 3),
                "Probability": probability
            })
        
        progress_bar.progress((i + 1) / len(stocks))

    df_results = pd.DataFrame(results)
    
    # Safety check in case no data was found
    if df_results.empty:
        st.warning("No data found for yesterday.")
        return
    
    # Add Probability column if missing (safety)
    if 'Probability' not in df_results.columns:
        df_results['Probability'] = 50

    top_15 = df_results.nlargest(15, 'Probability')
    
    st.subheader("Top 15 Highest Probability Setups - Yesterday")
    st.dataframe(top_15, use_container_width=True)
    st.success(f"Analyzed {len(results)} stocks for yesterday.")