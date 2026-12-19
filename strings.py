import re

# 1. Given the following sentence: Change all of the lowercase letters i, in reference to yourself, to the uppercase I
# Careful not to uppercase the i in the word pair

sentence = 'When i went to the mall i bought a pair of shoes.'


def capitalize_pronoun_i(text: str) -> str:
    """Uppercase the standalone pronoun "i" without touching letters inside words.

    A plain str.replace would turn "pair" into "paIr", so match on word
    boundaries instead. Single pass, O(n).
    """
    return re.sub(r"\bi\b", "I", text)



# 2. The history of Python is interesting but how many times does the letter a appear? Find a way to count both upper and lower case A's


def count_letter(text: str, letter: str) -> int:
    """Count occurrences of `letter` in `text`, ignoring case. O(n)."""
    target = letter.casefold()
    return sum(1 for ch in text if ch.casefold() == target)


py_history = 'Python, not to be confused with the snake, was created by Guido van Rossum and first released in 1991. Python was named after Monty Python\'s Flying Circus, a British comedy group that Guido enjoyed. As a successor to the ABC language, Python was designed to be readable and easy to learn. In December of 1989 Guido began implementation as a hobby project over Christmas, and by February 1991 he published the first version. This was somewhat of a lasting move at the time, with Python later becoming very popular around data analysis and automation.'


# 3. Given the following sentence: Uppercase the entire word scream each time it appears in the sentence
# I SCREAM, you SCREAM, we all SCREAM for icecream


def uppercase_word(text: str, word: str) -> str:
    """Uppercase every whole-word occurrence of `word`.

    Word boundaries keep "icecream" intact, since it contains "cream" but not
    the word "scream". O(n).
    """
    return re.sub(rf"\b{re.escape(word)}\b", word.upper(), text)


text = 'I scream, you scream, we all scream for icecream'


def main() -> None:
    print(capitalize_pronoun_i(sentence))
    print(f"Letter 'a' appears {count_letter(py_history, 'a')} times")
    print(uppercase_word(text, "scream"))


if __name__ == "__main__":
    main()
