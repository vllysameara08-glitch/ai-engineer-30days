from collections import Counter

def count_words(path):
    with open(path, encoding="utf-8") as f:
        text = f.read().lower()
    words = [w.strip(".,!?;:\"'()") for w in text.split()]
    words = [w for w in words if w]
    return len(words), Counter(words)

if __name__ == "__main__":
    path = input("Text file name: ")
    total, counts = count_words(path)
    print(f"Total words: {total}")
    print("Top 5 words:", counts.most_common(5))


    
