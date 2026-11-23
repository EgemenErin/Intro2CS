irregular_plurals = {
    'bus': 'buses',
    'child': 'children',
    'foot': 'feet',
    'tooth': 'teeth',
    'mouse': 'mice',
    'man': 'men',
    'woman': 'women',
    'person': 'people',
    'child': 'children',
    'foot': 'feet',
    'tooth': 'teeth',
    'mouse': 'mice',
}

def pluralize(word):
    if word in irregular_plurals:
        return irregular_plurals[word]
    elif word.endswith(('s', 'z', 'x')):
        return word + 'es'
    elif word.endswith('y') and word[-2] not in 'aeiou':
        return word[:-1] + 'ies'
    else:
        return word + 's'

for word in ['bus', 'child', 'apple', 'yummy']:
    print(pluralize(word))