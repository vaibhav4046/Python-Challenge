# 1. Given the following sentence: Change all of the lowercase letters i, in reference to yourself, to the uppercase I
# Careful not to uppercase the i in the word pair

sentence = 'When i went to the mall i bought a pair of shoes.'

# tried sentence.replace('i', 'I') first but it wrecks "pair" -> "paIr" lol
# so splitting into words and only fixing the ones that are exactly 'i'
words = sentence.split(' ')
new_words = []
for w in words:
    if w == 'i':
        new_words.append('I')
    else:
        new_words.append(w)
sentence = ' '.join(new_words)
print(sentence)


# 2. The history of Python is interesting but how many times does the letter a appear? Find a way to count both upper and lower case A's

py_history = 'Python, not to be confused with the snake, was created by Guido van Rossum and first released in 1991. Python was named after Monty Python\'s Flying Circus, a British comedy group that Guido enjoyed. As a successor to the ABC language, Python was designed to be readable and easy to learn. In December of 1989 Guido began implementation as a hobby project over Christmas, and by February 1991 he published the first version. This was somewhat of a lasting move at the time, with Python later becoming very popular around data analysis and automation.'

# just loop thru every letter and lowercase it so 'A' and 'a' both count
count_a = 0
for letter in py_history:
    if letter.lower() == 'a':
        count_a += 1
print("number of a's:", count_a)


# 3. Given the following sentence: Uppercase the entire word scream each time it appears in the sentence
# I SCREAM, you SCREAM, we all SCREAM for icecream

text = 'I scream, you scream, we all scream for icecream'

# icecream only has "cream" not "scream" so replace wont touch it
text = text.replace('scream', 'SCREAM')
print(text)
