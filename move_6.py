def classify_move(df_day):
    """
    Move 6: Small dip then higher crossover / Fake rally rollover
    From your handwritten notes:
    - Small dip in the morning or during the day
    - Then a crossover higher (fake rally)
    - Often fails and reverses lower
    - Classic "patience pays off" trap for longs
    """
    if len(df_day) < 50:
        return None, None

    open_price = df_day['open'].iloc[0]
    close_price = df_day['close'].iloc[-1]
    net_change_pct = (close_price - open_price) / open_price * 100

    # Find the lowest point (small dip)
    min_price = df_day['low'].min()
    dip_pct = (min_price - open_price) / open_price * 100

    # Recovery after the dip (crossover higher)
    recovery_pct = (close_price - min_price) / min_price * 100

    # Late reversal or failure (fake rally)
    late_df = df_day.iloc[-len(df_day)//2:]
    late_change = (late_df['close'].iloc[-1] - late_df['open'].iloc[0]) / late_df['open'].iloc[0] * 100

    # Chop and volume confirmation
    chop = df_day['close'].diff().abs().mean() / (df_day['high'].max() - df_day['low'].min() + 1e-6)

    is_move_6 = (
        dip_pct < -0.4 and                # Small dip
        recovery_pct > 0.6 and            # Crossover higher (fake rally)
        late_change < 0.2 and             # Fails to hold or reverses
        chop > 0.6                        # Relatively choppy
    )

    if is_move_6:
        return 6, "Small dip then higher crossover / Fake rally rollover (Move 6)"
    else:
        return None, None