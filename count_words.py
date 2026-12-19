def count_words(path):
    with open(path, "r") as file:
        return len(file.read().split())


with open("sample.txt", "w") as file:
    file.write("the quick brown fox\njumps")

assert count_words("sample.txt") == 5
print("All good")
