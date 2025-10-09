def add(*args):
    print(args)

def test(**kwargs):
    print(kwargs)

def all(*args, **kwargs):
    print(args)
    print(kwargs)


add(1, 2, 3, 4)
test(v1=1, v2=2)
all(1, 2, 3, 4, v1=1, v2=2)