import random
class Random:
    def __init__(self):
        self.name = ['JJ', 'Sarah', 'Stephanie', 'Justice', 'Richmond', 'John', 'Paul', 'Alex', 'Alexandra']

    def random_number(self):
        return random.randint(0, 10001)

    def random_name(self):
        return random.choice(self.name)

random_obj = Random()
print(random_obj.random_number())
print(random_obj.random_name())

for i in range(10):
    print(random_obj.random_number())
