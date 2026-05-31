def classify_move(df_day):
    """
    Move 5: Choppy / directionless day
    From your handwritten notes:
    - High chop score (price oscillates without clear direction)
    - Small net change (usually < 0.45%)
    - No strong trend, frustrating "drive you nuts" day
    - Often seen after a Move 1 or before a real move (2/3)
    """
    if len(df_day) < 50:
        return None, None

    # Core calculations
    open_price = df_day['open'].iloc[0]
    close_price = df_day['close'].iloc[-1]
    net_change_pct = (close_price - open_price) / open_price * 100

    # Chop score (higher = choppier = more likely Move 5)
    returns = df_day['close'].diff().abs()
    range_size = df_day['high'].max() - df_day['low'].min()
    chop_score = returns.mean() / (range_size + 1e-6) if range_size > 0 else 1.0

    # Final decision for Move 5
    is_move_5 = (chop_score > 0.65) or (abs(net_change_pct) < 0.45)

    if is_move_5:
        return 5, "Choppy / directionless day (Move 5 - high chop, small net change)"
    else:
        return None, None