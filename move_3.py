def classify_move(df_day):
    """
    Move 3: Holy Grail - Gap Down + Rapid Reversal Higher
    From your handwritten notes:
    - Gap down at the open
    - Rapid recovery higher within 15-60 minutes
    - Strong volume on the reversal
    - Classic bullish continuation after the gap down
    """
    if len(df_day) < 50:
        return None, None

    # Gap down
    open_price = df_day['open'].iloc[0]
    prev_close = df_day['close'].iloc[0]   # first bar close is used as proxy for previous close
    gap_pct = (open_price - prev_close) / prev_close * 100

    # Find the lowest point after open
    post_open = df_day.iloc[1:]
    if len(post_open) == 0:
        return None, None
    
    min_idx = post_open['low'].idxmin()
    min_price = post_open.loc[min_idx, 'low']
    recovery_pct = (df_day['close'].iloc[-1] - min_price) / min_price * 100

    # Volume on reversal
    reversal_bars = df_day.iloc[min_idx:]
    avg_vol = df_day['volume'].mean()
    reversal_vol_ratio = reversal_bars['volume'].mean() / avg_vol if avg_vol > 0 else 1

    # Final decision for Move 3
    is_move_3 = (
        gap_pct <= -0.6 and
        recovery_pct > 0.5 and
        reversal_vol_ratio > 1.8
    )

    if is_move_3:
        return 3, "Gap down + rapid reversal higher (Holy Grail - Move 3)"
    else:
        return None, None