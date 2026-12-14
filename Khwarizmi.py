words = ["bus", "box", "city", "day", "cat", "buzz", "child", "mouse"]
irregular_plural = {"child": "children", "mouse": "mice"}
plurals = []
for word in words:
    if word in irregular_plural:
        plural = irregular_plural[word]
    elif word[-1] in "sxz":
        plural = word + "es"
    elif word[-1] == "y" and word[-2] not in "aeiou":
        plural = word[:-1] + "ies"    
    else:
        plural = word + "s"
    plurals.append(plural)
    vowel = 0
    for letter in plural:
        if letter in "aeiou":
            vowel += 1
    print(word, plural, vowel)
total = 0
index = 0   
while total < 30:
    total += len(plurals[index])
    index += 1
print(index)