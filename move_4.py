def classify_move(df_day):
    """
    Move 4: Fake Crash / Gap Lower then Recovery Higher
    From your handwritten notes:
    - Gap lower at the open
    - Failed breakdown (price goes lower but reverses)
    - Closes higher than open or near the highs
    - Often looks like a "fake crash"
    """
    if len(df_day) < 50:
        return None, None

    open_price = df_day['open'].iloc[0]
    close_price = df_day['close'].iloc[-1]
    net_change_pct = (close_price - open_price) / open_price * 100

    # Gap lower
    prev_close = df_day['close'].iloc[0]  # proxy for previous close
    gap_pct = (open_price - prev_close) / prev_close * 100

    # Recovery from the low
    min_price = df_day['low'].min()
    recovery_pct = (close_price - min_price) / min_price * 100 if min_price != open_price else 0

    # Failed breakdown + closes higher
    is_move_4 = (
        gap_pct <= -0.6 and
        recovery_pct > 0.8 and
        net_change_pct > 0.3
    )

    if is_move_4:
        return 4, "Gap lower + failed breakdown + closes higher (Move 4 - Fake Crash)"
    else:
        return None, None