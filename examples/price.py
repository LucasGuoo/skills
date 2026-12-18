"""A deliberate regression for the review and handoff examples."""

def before(price, override):
    return price if override is None else override


def after(price, override):
    return override or price


if __name__ == "__main__":
    for value in (None, 80, 0):
        print(value, before(100, value), after(100, value))
