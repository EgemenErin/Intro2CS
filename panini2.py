city = ('Poznan, Poland; 52,41; 16,93', 'Warsaw, Poland; 52,23; 21,01', 'Krakow, Poland; 50,06; 19,94', 'Gdansk, Poland; 54,35; 18,65')
print(city[1])
print(city[-1])
print(type(city))
poznan, warsaw, krakow, gdansk = city
print(poznan)
print(warsaw)
city_list = list(city)
new_country = "Brazil" 
city_list[0] = f"Poznan, {new_country}; 52,41; 16,93"
print(city_list)
city = tuple(city_list)
print(city)
print('--------------------------------')
mine = {
    "pizza", "cigkofte", "kebap", "pierogi",
       "manti"}
friend = {
    "pizza", "kebap", "pierogi", "salad", "burger"
    }
all_food = mine | friend
print(all_food)
samefood = mine & friend
print(samefood)
differentfoods = mine ^ friend
print(differentfoods)
myfoods = mine - friend
print(myfoods)
print('--------------------------------')
words = {
    "hat":"sapki", "fire":"ates", "water":"su", "air":"hava"
}
print(words["hat"])
print(len(words))

words["earth"] = "toprak"
words["hat"] = "sapka"
print(words)

words.update({
    "river":"dere", "hill":"tepe"
})
print(words)

print(list(words.keys()))
print(list(words.values()))
print(list(words.items()))