import os
import re
from collections import defaultdict

# Folder containing documents
DOC_FOLDER = "documents"

# Inverted index
index = defaultdict(set)

def tokenize(text):
    words = re.findall(r'\b\w+\b', text.lower())
    return words

def build_index():
    for file in os.listdir(DOC_FOLDER):
        path = os.path.join(DOC_FOLDER, file)

        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
            words = tokenize(text)

            for word in words:
                index[word].add(file)

def search(query):
    words = tokenize(query)

    results = None

    for word in words:
        if word in index:
            if results is None:
                results = index[word]
            else:
                results = results.intersection(index[word])
        else:
            return set()

    return results if results else set()

def main():
    print("Building search index...")
    build_index()
    print("Search engine ready!\n")

    while True:
        query = input("Enter search query (or 'exit'): ")

        if query.lower() == "exit":
            break

        results = search(query)

        if results:
            print("Found in documents:")
            for doc in results:
                print("-", doc)
        else:
            print("No results found.")

        print()

if __name__ == "__main__":
    main()
