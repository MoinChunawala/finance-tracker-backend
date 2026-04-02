import datetime

def get_current_timestamp():
    # Helper to get current time. Mostly for logging right now.
    return datetime.datetime.now()

def calc_net_balance(total_in, total_out):
    """
    Safely compute the balance to avoid NoneType math errors
    which I kept running into earlier...
    """
    inc = total_in if total_in is not None else 0.0
    exp = total_out if total_out is not None else 0.0
    return round(inc - exp, 2)
