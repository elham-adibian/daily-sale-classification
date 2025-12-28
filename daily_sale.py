def daily_sale(sale):
    if sale == 0:
        return "no sale"
    elif sale < 10000000:
        return "low sale"
    elif sale <= 50000000:
        return "medium sale"
    else:
        return "high sale"
