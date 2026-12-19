# 1. Using dictionary key access (both bracket and get), modify the existing object values to replace the information with your own

me = {
    'name': 'Jake Overall',
    'age': 29,
    'hair color': 'brown'
}

# Bracket access assigns; .get() reads without raising KeyError on a missing key.
me['name'] = 'Vaibhav Lalwani'
me['age'] = 25
me['hair color'] = 'black'


# 2. Iterate over the object to print the property or key names


def main() -> None:
    print(me.get('name'), me.get('age'), me.get('hair color'))
    # Iterating a dict yields its keys.
    for key in me:
        print(key)


if __name__ == "__main__":
    main()
