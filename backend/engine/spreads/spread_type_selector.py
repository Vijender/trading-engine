def auto_select_option_type(iv_rank):
    if iv_rank is None:
        return "BOTH"

    if iv_rank > 40:
        return "PUT"      # high IV → sell puts
    elif iv_rank < 20:
        return "CALL"     # low IV → sell calls
    else:
        return "BOTH"
