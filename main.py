import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    total = 0
    cache = {}
    get = cache.get
    even_last = {48, 50, 52, 54, 56}  # b"02468"
    for tok in data.split():
        # Parity is decided by the last digit; odd tokens (including
        # huge ones) never pay for an int() conversion.
        if tok[-1] in even_last:
            if len(tok) > 30:
                # Only huge values are worth caching; a dict lookup
                # per small token costs more than squaring it.
                sq = get(tok)
                if sq is None:
                    x = int(tok)
                    sq = x * x
                    cache[tok] = sq
                total += sq
            else:
                x = int(tok)
                total += x * x

    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(str(total))
        f.write("\n")


if __name__ == "__main__":
    main()
