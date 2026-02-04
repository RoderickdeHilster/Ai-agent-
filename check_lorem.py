from config import MAX_CHARS

print("MAX_CHARS:", MAX_CHARS)

with open("calculator/lorem.txt", "r") as f:
    data = f.read()
    print("lorem length:", len(data))