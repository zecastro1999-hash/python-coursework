def reverse_words(sentence):
    words = sentence.split(" ")
    reversed_list = []
    for word in words:
        rev_word = ""
        for i in range(len(word) - 1, -1, -1):
            rev_word += word[i]
        reversed_list.append(rev_word)
    return " ".join(reversed_list)


sentence = "Python is awesome"
result = reverse_words(sentence)
print(result)  # Output: nohtyP si emosewa
