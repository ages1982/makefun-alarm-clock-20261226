"""Write the entry text."""
import os

TEXT = 'I rang, he snoozed, I rang louder, he negotiated — by 8:40 I was no longer an alarm, I was a suggestion.'
assert 1 <= len(TEXT) <= 200

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
