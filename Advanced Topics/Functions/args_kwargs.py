# Args and Kwargs

def func(*args, **kwargs): # args: list, kwargs: dict
    print(type(args), args)
    print(type(kwargs), kwargs)

print(func('1', '2', name="santhoshsivan", class_="CSE-B"))

# def function -> creating a normal function ( reusability )
# lambda function -> creating a anonymous function ( temporary usage )