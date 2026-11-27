import random
import string

digit = random.choices(string.digits,k=3)
alpha = random.choices(string.ascii_letters,k=2)
special =random.choices("!@#$%^&*()",k=2)
id =digit +alpha + special
random.shuffle(id)