REVIEW = "Four billion years of watching: great oceans, brave little apes, and a worrying new hobby of setting the furniture on fire. Three stars."


def main():
    import pathlib

    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(REVIEW, encoding="utf-8")


main()
