import os

ENTRY = (
    "Fry 250g gnocchi untouched 3 min in 50g foaming butter till deep gold, "
    "flip once, off heat toss in 1 tsp soy sauce: glossy, hazelnut-rich, steakhouse-crisp."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
