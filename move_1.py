def classify_move(df_day):
    """
    Move 1: Strong steady grind higher (Boring Bull Grind)
    From your handwritten notes:
    - Steady upward bias with very low chop
    - Banks quietly buying dips (shallow pullbacks)
    - No late-day rollover
    - Volume steady or increasing
    """
    if len(df_day) < 50:
        return None, None

    # Core calculations
    open_price = df_day['open'].iloc[0]
    close_price = df_day['close'].iloc[-1]
    net_change_pct = (close_price - open_price) / open_price * 100

    # Chop score (lower = smoother = more likely Move 1)
    returns = df_day['close'].diff().abs()
    range_size = df_day['high'].max() - df_day['low'].min()
    chop_score = returns.mean() / (range_size + 1e-6) if range_size > 0 else 1.0

    # Shallow pullbacks (banks buying dips)
    max_pullback = (df_day['low'].min() - open_price) / open_price * 100
    shallow_dips = max_pullback > -0.5

    # No late-day rollover
    late_df = df_day.iloc[-100:]
    late_rollback = late_df['close'].iloc[-1] < late_df['high'].max() * 0.995

    # Volume trend (not fading)
    volume_trend = df_day['volume'].iloc[-100:].mean() > df_day['volume'].iloc[:100].mean() * 0.85

    # Final decision for Move 1
    is_move_1 = (net_change_pct > 0.28) and (chop_score < 0.55) and shallow_dips and not late_rollback and volume_trend

    if is_move_1:
        return 1, "Strong steady grind higher (Move 1 - Banks buying dips, low chop, shallow pullbacks)"
    else:
        return None, None