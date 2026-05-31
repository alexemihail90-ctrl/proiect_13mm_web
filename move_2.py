def classify_move(df_day):
    """
    Move 2: Early strength then reversal lower
    From your handwritten notes:
    - Gap higher in the morning or early strength
    - Then clear reversal lower during the day
    - Often increased volume on the downside
    - Classic bearish reversal after initial buying
    """
    if len(df_day) < 50:
        return None, None

    # Core calculations
    open_price = df_day['open'].iloc[0]
    close_price = df_day['close'].iloc[-1]
    net_change_pct = (close_price - open_price) / open_price * 100

    # Early strength (first part of the day)
    early_df = df_day.iloc[:len(df_day)//3]
    early_change = (early_df['close'].iloc[-1] - early_df['open'].iloc[0]) / early_df['open'].iloc[0] * 100 if len(early_df) > 1 else 0

    # Late reversal lower
    late_df = df_day.iloc[-len(df_day)//2:]
    late_change = (late_df['close'].iloc[-1] - late_df['open'].iloc[0]) / late_df['open'].iloc[0] * 100 if len(late_df) > 1 else 0

    # Chop score
    returns = df_day['close'].diff().abs()
    range_size = df_day['high'].max() - df_day['low'].min()
    chop_score = returns.mean() / (range_size + 1e-6) if range_size > 0 else 1.0

    # Volume increase on reversal (key for Move 2)
    early_vol = df_day['volume'].iloc[:len(df_day)//2].mean()
    late_vol = df_day['volume'].iloc[-len(df_day)//2:].mean()
    volume_increase_on_reversal = late_vol > early_vol * 1.3

    # Final decision for Move 2
    is_move_2 = (
        early_change > 0.3 and                  # Early strength
        late_change < -0.3 and                  # Reversal lower
        net_change_pct < 0.1 and                # Overall small or negative net change
        chop_score > 0.65 and                   # Relatively choppy
        volume_increase_on_reversal             # Volume picks up on the sell-off
    )

    if is_move_2:
        return 2, "Early strength then reversal lower (Move 2 - Volume increase on downside)"
    else:
        return None, None