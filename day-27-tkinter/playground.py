def add(*args):
    print(args[1])
    sum = 0
    for n in args:
        sum += n
    return sum

# print(add(1,2,3,4,5,6,7,8,9,10))

#######################

def calc(n, **kwargs):
    # print(kwargs)
    # for key, value in kwargs.items():
    #     print(key, value)
    # print(kwargs['add'])

    n += kwargs['add']
    n += kwargs['multiply']
    print(n)


calc(2, add=3, multiply=4)

class Car:

    def __init__(self, **kw):
        self.make = kw.get('make')
        self.model = kw.get('model')
        self.color = kw.get('color')
        self.seats = kw.get('seats')

my_car = Car(make="BMW")
print(my_car.model)