# 6.Lookup

look_up={"store":"shop","bike":"scooter","candy":"chocolate","coffee":"tea","father":"mother"}
sentence=input("Enter a sentence:")
words = sentence.split()
new_words = [look_up.get(word, word) for word in words]
new_sentence = " ".join(new_words)
print(new_sentence)
