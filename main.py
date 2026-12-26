import os

# Revised: jealous-mug voice, water bottle as rival, printer as rebound.
# The triple "still" builds rhythm; punchline lands last. Under 160 chars.
LINE = "3pm check-in: still empty, still on your desk, still watching you flirt with the water bottle. Refill me before I start dating the printer."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
