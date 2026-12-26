import os

ENTRY = (
    "I had 12% left, but you opened the camera, the maps, and your ex's wedding story, "
    "so I chose a dignified exit at 6:40."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
