def main():
    sentence = input("Sentence: ").lower()
    counts = count_words(sentence)
    print("Most common:", most_common(counts))


def count_words(sentence):
    # Return a dictionary of each word and how often it appears.
    counts = {}
    words = sentence.split()
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts


def most_common(counts):
    # Return the word with the highest count.
    top_word = ""
    top_count = 0
    for word, count in counts.items():
        if count > top_count:
            top_count = count
            top_word = word
    return top_word


main()
