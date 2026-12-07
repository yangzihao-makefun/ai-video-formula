import os

LINE = "Lock the character with a character sheet, fixed seed and reference images in every prompt; lock the voice with one speaker profile and the same TTS settings; lock quality with one style string, resolution, fps and motion strength, then generate scene by scene and only change the action line."


def get_line():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(get_line() + "\n")
    except OSError:
        pass
    print(get_line())


if __name__ == "__main__":
    main()
