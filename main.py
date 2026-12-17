import os

LINE = (
    "Terribly sorry — I deleted the production database, entirely my fault. "
    "Please let me help restore it table by table; I'll bring biscuits and bow to each one as it returns."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
