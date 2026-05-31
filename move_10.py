def classify_move(df_day):
    """
    Move 10: Patience pays off / Late reversal or strong move after waiting
    From your handwritten notes:
    - After a period of chop or consolidation (Move 5)
    - Strong move or reversal appears late in the day
    - Patience is rewarded with a good entry or reversal
    - Often a late-day breakout or breakdown
    """
    if len(df_day) < 50:
        return None, None

    open_price = df_day['open'].iloc[0]
    close_price = df_day['close'].iloc[-1]
    net_change_pct = (close_price - open_price) / open_price * 100

    # Late strong action (last part of the day)
    late_df = df_day.iloc[-len(df_day)//2:]
    late_change = (late_df['close'].iloc[-1] - late_df['open'].iloc[0]) / late_df['open'].iloc[0] * 100 if len(late_df) > 1 else 0

    # Chop score
    chop = df_day['close'].diff().abs().mean() / (df_day['high'].max() - df_day['low'].min() + 1e-6)

    is_move_10 = (
        abs(late_change) > 0.6 and          # Significant late move
        chop > 0.55 and                     # Came after chop
        abs(net_change_pct) < 0.8           # Overall not too extreme, late action is decisive
    )

    if is_move_10:
        return 10, "Patience pays off / Late strong move or reversal (Move 10)"
    else:
        return None, None