# 1. Given the following sentence: Change all of the lowercase letters i, in reference to yourself, to the uppercase I
# Careful not to uppercase the i in the word pair

sentence = 'When i went to the mall i bought a pair of shoes.'

# can't just .replace('i', 'I') or "pair" turns into "paIr" so go word by word
words = sentence.split(' ')
fixed = []
for w in words:
    if w == 'i':
        fixed.append('I')
    else:
        fixed.append(w)
sentence = ' '.join(fixed)
print(sentence)   # When I went to the mall I bought a pair of shoes.


# 2. The history of Python is interesting but how many times does the letter a appear? Find a way to count both upper and lower case A's

py_history = 'Python, not to be confused with the snake, was created by Guido van Rossum and first released in 1991. Python was named after Monty Python\'s Flying Circus, a British comedy group that Guido enjoyed. As a successor to the ABC language, Python was designed to be readable and easy to learn. In December of 1989 Guido began implementation as a hobby project over Christmas, and by February 1991 he published the first version. This was somewhat of a lasting move at the time, with Python later becoming very popular around data analysis and automation.'

# one pass over the string, lower() so A and a both count
count_a = 0
for ch in py_history:
    if ch.lower() == 'a':
        count_a += 1
print(count_a)


# 3. Given the following sentence: Uppercase the entire word scream each time it appears in the sentence
# I SCREAM, you SCREAM, we all SCREAM for icecream

text = 'I scream, you scream, we all scream for icecream'

# icecream doesn't have "scream" in it (its "cream") so replace is safe here
text = text.replace('scream', 'SCREAM')
print(text)   # I SCREAM, you SCREAM, we all SCREAM for icecream
