import random
def random_number():
    return random.randint(0, 10001)
def random_name():
    name = ['JJ', 'Sarah', 'Stephanie', 'Justice', 'Richmond']
    return random.choice(name)

print(random_number())
print(random_name())