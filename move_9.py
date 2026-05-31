def classify_move(df_day):
    """
    Move 9: Tight consolidation / low volatility range
    From your handwritten notes:
    - Very tight trading range
    - Low volatility and low chop
    - Often appears after news/events (e.g. post-FED)
    - Requires patience - "patience pays off"
    - Usually leads to a strong breakout (Move 1 or Move 3)
    """
    if len(df_day) < 50:
        return None, None

    # Core calculations
    open_price = df_day['open'].iloc[0]
    close_price = df_day['close'].iloc[-1]
    net_change_pct = (close_price - open_price) / open_price * 100

    # Very low chop / tight range
    range_size = df_day['high'].max() - df_day['low'].min()
    chop_score = df_day['close'].diff().abs().mean() / (range_size + 1e-6) if range_size > 0 else 1.0

    # Low volatility check
    is_tight_range = chop_score < 0.45 and abs(net_change_pct) < 0.6

    if is_tight_range:
        return 9, "Tight consolidation / low volatility range (Move 9 - patience pays off)"
    else:
        return None, None