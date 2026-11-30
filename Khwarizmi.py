words = 100
wordstolearn = 1000
wordseveryday = 30
wordsforgot = 0.02
days = 0

while words < wordstolearn:
    words += wordseveryday
    words *= (1 - wordsforgot)
    words = round(words, 1)
    days += 1
print(words, days)