# 1. Using dictionary key access (both bracket and get), modify the existing object values to replace the information with your own

me = {
    'name': 'Jake Overall',
    'age': 29,
    'hair color': 'brown'
}

# bracket access to change values
me['name'] = 'Vaibhav Lalwani'
me['age'] = 25
# .get() only reads a value, it can't set one, so use it to check what's there now
print(me.get('name'), me.get('age'))
# if i want to set something with a method then update() does it
me.update({'hair color': 'black'})
print(me.get('hair color'))


# 2. Iterate over the object to print the property or key names

for key in me:
    print(key)
