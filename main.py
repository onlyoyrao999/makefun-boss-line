import os

LINE = "You renamed my deck final_v7_REAL, pitched it at all-hands as your idea, then pinged me at 2am for 'one tiny tweak' — you promoted my work and demoted my sleep."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
