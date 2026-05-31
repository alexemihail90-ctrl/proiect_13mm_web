def classify_move(df_day):
    """
    Move 11: Pyramid Pattern (Exhaustion Pyramid)
    From your handwritten notes:
    - Multiple attempts to push higher (in uptrend) or lower (in downtrend)
    - Each successive push is weaker than the previous one
    - Decreasing momentum, forming a pyramid shape
    - Signals exhaustion of the current trend
    - High-probability reversal setup
    """
    if len(df_day) < 60:
        return None, None

    # Split the day into segments to detect pyramid shape
    segments = 4
    segment_size = len(df_day) // segments
    highs = []
    lows = []

    for i in range(segments):
        seg = df_day.iloc[i*segment_size:(i+1)*segment_size]
        highs.append(seg['high'].max())
        lows.append(seg['low'].min())

    # Check for bearish pyramid (weakening highs)
    bearish_pyramid = all(highs[i] > highs[i+1] for i in range(len(highs)-1))

    # Check for bullish pyramid (weakening lows)
    bullish_pyramid = all(lows[i] < lows[i+1] for i in range(len(lows)-1))

    # Chop score (pyramid usually appears in choppy conditions)
    chop = df_day['close'].diff().abs().mean() / (df_day['high'].max() - df_day['low'].min() + 1e-6)

    if (bearish_pyramid or bullish_pyramid) and chop > 0.55:
        direction = "Bearish" if bearish_pyramid else "Bullish"
        return 11, f"Pyramid Pattern / Exhaustion Reversal (Move 11 - {direction})"
    else:
        return None, None