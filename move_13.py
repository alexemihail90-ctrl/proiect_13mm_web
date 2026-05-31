def classify_move(df_day):
    """
    Move 13: Gap Lower High-Volume Reversal
    From your handwritten notes:
    - Gap lower at the open with high volume
    - Strong reversal higher during the day
    - High-volume confirmation on the upside
    - Classic bullish reversal after the gap down
    """
    if len(df_day) < 50:
        return None, None

    open_price = df_day['open'].iloc[0]
    close_price = df_day['close'].iloc[-1]
    net_change_pct = (close_price - open_price) / open_price * 100

    # Gap lower
    prev_close = df_day['close'].iloc[0]  # proxy for previous close
    gap_pct = (open_price - prev_close) / prev_close * 100

    # Find the lowest point after open
    min_price = df_day['low'].min()
    recovery_pct = (close_price - min_price) / min_price * 100 if min_price != open_price else 0

    # Volume on reversal
    reversal_bars = df_day.iloc[df_day['low'].idxmin():]
    avg_vol = df_day['volume'].mean()
    reversal_vol_ratio = reversal_bars['volume'].mean() / avg_vol if avg_vol > 0 else 1

    is_move_13 = (
        gap_pct <= -0.6 and
        recovery_pct > 0.8 and
        reversal_vol_ratio > 1.8
    )

    if is_move_13:
        return 13, "Gap lower high-volume reversal (Move 13)"
    else:
        return None, None