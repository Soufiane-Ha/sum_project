def sum_n(tab:list) :
    if any(n<0 for n in tab):
        raise ValueError("there number negative")
    return sum(n for n in tab)
    