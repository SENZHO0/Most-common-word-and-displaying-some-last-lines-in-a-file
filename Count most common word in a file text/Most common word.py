file_name = input("Enter the file name: ")
file = open(file_name)

word_count = {}

for line in file:
    words = line.split()

    for word in words:
        clean_word = word.strip(".,").lower()

        if clean_word != "":
            if clean_word in word_count:
                word_count[clean_word] += 1
            else:
                word_count[clean_word] = 1

file.close()

common_word = max(word_count.values())

print("\nMost common word: ")
for word in word_count:
    if word_count[word] == common_word:
        print(f"{word}: {common_word} times")