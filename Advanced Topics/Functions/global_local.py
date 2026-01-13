x = "global variable"

def outer():
    y = "local variable"

    def inner():
        nonlocal y
        y = "modified by nonlocal"
    
    inner()
    print("Inner y:", y)

def change_global():
    global x
    x = "modified globally"

change_global()
print("Global x:", x)
outer()
