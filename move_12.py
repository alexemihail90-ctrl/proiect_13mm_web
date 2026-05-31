def classify_move(df_day):
    """
    Move 12: Smile Face False Breakdown
    From your handwritten notes:
    - Price breaks below support or previous low (false breakdown)
    - Forms a "smile face" shape (quick dip then quick recovery)
    - Often traps shorts
    - High-probability reversal higher
    - Classic "fake breakdown" setup
    """
    if len(df_day) < 50:
        return None, None

    open_price = df_day['open'].iloc[0]
    close_price = df_day['close'].iloc[-1]
    net_change_pct = (close_price - open_price) / open_price * 100

    # Find the lowest point (false breakdown)
    min_price = df_day['low'].min()
    dip_pct = (min_price - open_price) / open_price * 100

    # Recovery after the breakdown
    recovery_pct = (close_price - min_price) / min_price * 100 if min_price != open_price else 0

    # Chop score (false breakdown usually in choppy conditions)
    chop = df_day['close'].diff().abs().mean() / (df_day['high'].max() - df_day['low'].min() + 1e-6)

    is_move_12 = (
        dip_pct <= -0.6 and           # False breakdown below support
        recovery_pct >= 0.7 and       # Quick recovery ("smile face")
        net_change_pct > 0.2 and      # Closes positive or near highs
        chop > 0.55                   # Came after choppy action
    )

    if is_move_12:
        return 12, "Smile Face False Breakdown (Move 12 - trap for shorts, reversal higher)"
    else:
        return None, None