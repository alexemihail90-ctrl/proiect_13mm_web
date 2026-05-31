def classify_move(df_day):
    """
    Move 7: Late Reversal / Exhaustion Reversal
    From your handwritten notes:
    - Strong move in one direction early or mid-day
    - Late-day reversal in the opposite direction
    - Often on increased volume
    - Classic "patience pays off" setup for the opposite side
    """
    if len(df_day) < 50:
        return None, None

    open_price = df_day['open'].iloc[0]
    close_price = df_day['close'].iloc[-1]
    net_change_pct = (close_price - open_price) / open_price * 100

    # Split day into early and late
    mid = len(df_day) // 2
    early_df = df_day.iloc[:mid]
    late_df = df_day.iloc[mid:]

    early_change = (early_df['close'].iloc[-1] - early_df['open'].iloc[0]) / early_df['open'].iloc[0] * 100 if len(early_df) > 1 else 0
    late_change = (late_df['close'].iloc[-1] - late_df['open'].iloc[0]) / late_df['open'].iloc[0] * 100 if len(late_df) > 1 else 0

    # Volume increase on reversal
    early_vol = early_df['volume'].mean()
    late_vol = late_df['volume'].mean()
    volume_increase = late_vol > early_vol * 1.4

    # Chop score
    chop = df_day['close'].diff().abs().mean() / (df_day['high'].max() - df_day['low'].min() + 1e-6)

    is_move_7 = (
        abs(early_change) > 0.5 and          # Strong early move
        late_change * early_change < 0 and   # Reversal in opposite direction
        abs(late_change) > 0.4 and           # Significant reversal
        volume_increase                      # Volume supports the reversal
    )

    if is_move_7:
        return 7, "Late reversal / exhaustion reversal (Move 7 - patience pays off)"
    else:
        return None, None