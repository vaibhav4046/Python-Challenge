import re

"""Imagine you work for Crayola and your boss just told you that the Crayola1990 API needs to have a url slug generated for all of the colors names.
To do this, you need to lowercase and hyphenate each color in the following list.
You cannot edit the values in the list by hand as your boss is wanting a loop that can be applied to any set of crayola boxes in the future.
"""

crayola1990 = [
    'Scarlet',
    'Sunset Orange',
    'Vivid Tangerine',
    'Macaroni and Cheese',
    'Mango Tango',
    'Banana Mania',
    'Dandelion',
    'Canary',
    'Inchworm',
    'Asparagus',
    'Granny Smith Apple',
    'Fern',
    'Shamrock',
    'Mountain Meadow',
    'Jungle Green',
    'Caribbean Green',
    'Tropical Rain Forest',
    'Robins Egg Blue',
    'Teal Blue',
    'Outer Space',
    'Pacific Blue',
    'Cerulean',
    'Denim',
    'Wild Blue Yonder',
    'Indigo',
    'Manatee',
    'Blue Bell',
    'Purple Heart',
    'Royal Purple',
    'Wisteria',
    'Vivid Violet',
    'Purple Mountains Majesty',
    'Fuchsia',
    'Pink Flamingo',
    'Jazzberry Jam',
    'Eggplant',
    'Cerise',
    'Wild Strawberry',
    'Cotton Candy',
    'Razzmatazz',
    'Pig Pink',
    'Blush',
    'Tickle Me Pink',
    'Mauvelous',
    'Pink Sherbert',
    'Fuzzy Wuzzy',
    'Beaver',
    'Tumbleweed',
    'Desert Sand',
    'Almond',
    'Shadow',
    'Timberwolf',
    'Antique Brass'
]

# Create a loop that will iterate over each item in the list and then use the String methods to modify the value at the current position in the list

# ***** HINTS *******
# Remember strings are immutable but the value of a variable can be adjusted as often as needed.
# Take advantage of the methods available on strings https://docs.python.org/3/library/stdtypes.html#string-methods
# There are multiple ways to do something like this but you might consider using split and join


def slugify(name: str) -> str:
    """Lowercase `name` and hyphenate it into a URL-safe slug.

    Any run of non-alphanumeric characters collapses to a single hyphen, so
    apostrophes, ampersands and repeated spaces in future boxes are handled.
    """
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def slugify_all(names: list[str]) -> list[str]:
    """Return slugs for every name without mutating the input. O(total chars)."""
    return [slugify(name) for name in names]


crayola1990_slugs = slugify_all(crayola1990)


def main() -> None:
    for slug in crayola1990_slugs:
        print(slug)


if __name__ == "__main__":
    main()
