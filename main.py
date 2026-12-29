import os

TEXT = "Combine 1 cup flour, 2 tsp baking powder, 1/4 tsp soda, 1 cup buttermilk, 1 egg and 2 tbsp butter; rest 5 min; cook on medium heat until bubbles pop and hold, then flip once."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
