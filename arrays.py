# 1. What is the length of the contacts list?

contacts = []

initial_count = len(contacts)  # 0


# 2. Add the following people to the contacts list.

jake = {
    'name': 'Jake Overall',
    'email': 'jake.overall@boisecodeworks.com',
    'title': 'founder'
}

matt = {
    'name': 'Matt Overall',
    'email': 'matt.overall@boisecodeworks.com',
    'title': 'founder'
}

tony = {
    'name': 'Mark Ohnsman',
    'email': 'mark@boisecodeworks.com',
    'title': 'instructor'
}

andrew = {
    'name': 'Darryl Kilzer',
    'email': 'darryl@boisecodeworks.com',
    'title': 'instructor'
}

tom = {
    'name': 'Tom Day',
    'email': 'tom@boisecodeworks.com',
    'title': 'instructor'
}


# 3. Woops after adding all of those people to the same contacts list you realized you need a list just the instructors.
# create a new variable named instructors and populate it using the contacts list.

contacts.extend([jake, matt, tony, andrew, tom])

# 3. Derive the instructors from the single source of truth (contacts).
INSTRUCTOR_TITLE = 'instructor'
instructors = [person for person in contacts if person['title'] == INSTRUCTOR_TITLE]


def main() -> None:
    print(f"Initial contacts: {initial_count}")
    print(f"Contacts now: {len(contacts)}")
    print(instructors)


if __name__ == "__main__":
    main()
