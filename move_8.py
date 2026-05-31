def classify_move(df_day):
    """
    Move 8: Small dip then higher crossover / Patience pays off
    From your handwritten notes:
    - Small dip during the day
    - Then a crossover higher (price breaks above previous high)
    - Often after a period of chop or consolidation
    - Signals continuation higher (bullish)
    - "Patience pays off" setup
    """
    if len(df_day) < 50:
        return None, None

    open_price = df_day['open'].iloc[0]
    close_price = df_day['close'].iloc[-1]
    net_change_pct = (close_price - open_price) / open_price * 100

    # Find the lowest point (small dip)
    min_price = df_day['low'].min()
    dip_pct = (min_price - open_price) / open_price * 100

    # Recovery and crossover higher
    recovery_pct = (close_price - min_price) / min_price * 100 if min_price != open_price else 0

    # Chop score
    chop = df_day['close'].diff().abs().mean() / (df_day['high'].max() - df_day['low'].min() + 1e-6)

    is_move_8 = (
        dip_pct <= -0.4 and          # Small dip
        recovery_pct >= 0.6 and      # Strong recovery / crossover higher
        net_change_pct > 0.3 and     # Overall positive day
        chop < 0.7                   # Not too choppy
    )

    if is_move_8:
        return 8, "Small dip then higher crossover / Patience pays off (Move 8)"
    else:
        return None, None