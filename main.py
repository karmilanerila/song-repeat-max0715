ENTRY = "'A Day in the Life' by The Beatles — four winters of turning the last chord up in my headphones, listening to three pianos die for 40 seconds; by the end, the only sound left is my room."

def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY.strip()
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
