import os
ENTRY = "Sorry I'm late — my GPS rerouted me through my own wedding, so I arrived late, married, and holding someone else's bouquet."
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
if __name__ == "__main__":
    main()
