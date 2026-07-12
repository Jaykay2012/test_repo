import random
class Random:
    def __init__(self):
        self.name = ['JJ', 'Sarah', 'Stephanie', 'Justice', 'Richmond']

    def random_number(self):
        return random.randint(0, 10001)

    def random_name(self):
        return random.choice(self.name)

random_obj = Random()
print(random_obj.random_number())
print(random_obj.random_name())