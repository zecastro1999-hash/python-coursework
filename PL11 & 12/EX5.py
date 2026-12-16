def word_counter(sentence):
    raw_words = sentence.split()
    total_words = len(raw_words)

    unique_words = []
    for w in raw_words:
        cleaned = w.strip(".,!?;:\"'()[]{}").lower()
        if cleaned != "" and cleaned not in unique_words:
            unique_words.append(cleaned)

    vowels = "aeiouAEIOU"
    modified_chars = []
    for ch in sentence:
        if ch in vowels:
            modified_chars.append("*")
        else:
            modified_chars.append(ch)
    modified_sentence = "".join(modified_chars)

    print(f"Total words: {total_words}")
    print(f"Unique words: {len(unique_words)}")
    print(f"Modified sentence: {modified_sentence}")


sentence = input("Enter a sentence: ")
word_counter(sentence)
