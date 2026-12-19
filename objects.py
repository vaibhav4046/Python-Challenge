# 1. Using dictionary key access (both bracket and get), modify the existing object values to replace the information with your own

me = {
    'name': 'Jake Overall',
    'age': 29,
    'hair color': 'brown'
}

# bracket way
me['name'] = 'Vaibhav Lalwani'
me['age'] = 25
# .get() can only read, not set, so using it to check the new values
print(me.get('name'), me.get('age'))
# update() is the method way of setting stuff
me.update({'hair color': 'black'})
print(me.get('hair color'))


# 2. Iterate over the object to print the property or key names

for key in me:
    print(key)
