import os

# Revised: 152 characters, dad signs his own text, thermostat joke lands first.
LINE = ("Dad here. Your mother says the thermostat is 'fine', so I am "
        "wearing two jumpers indoors. Also the Wi-Fi is down, hence "
        "this text from the garden. - Dad")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
