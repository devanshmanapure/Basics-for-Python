#Auto Corrector
corrections = {
    "teh": "the",
    "recieve": "receive",
    "definately": "definitely",
    "seperate": "separate",
    "wierd": "weird"
}
sentence = input("Enter sentence: ")
words = sentence.split()
for i in range(len(words)):
    if words[i] in corrections:
        words[i] = corrections[words[i]]
print("Corrected sentence:", " ".join(words))