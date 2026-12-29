# dictionary
# key value pair, it must be unique and immutable
log = {1: 'madhu', 2: 'dev', 3: 'rina'}
print(log)

# used in fetching the data we hv to specify the key in [] these brackets
print(log[1])
print(log.get(1))
print(log.get(4))
print(log.get(4, 'not found'))

# how to merge 2 lists into dictionary
keys = ['madhu', 'vishnu', 'sharavan']
value = ['python', 'java', 'c']
data = dict(zip(keys, value))
print(data)

# how to add values
data['monika'] = 'cs'
print(data)

# how to delete a value
del data['monika']
print(data)

# dictionaries having list inside and lists having dictionaries having lists inside
prog = {
    'amrita': 'aeee',
    'vit': 'viteee',
    'jee': ['jee mains', 'jee advanced'],
    'exams': {'jee main': 'nit', 'jee adv': 'iit', 'neet': 'medicine'}
}
print(prog['amrita'])
print(prog['exams'])
print(prog['exams']['jee main'])
