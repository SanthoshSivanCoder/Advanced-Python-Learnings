def add(x, y):
    return x+y

print(add(4,5))

# Lambda function is nothing but, actually an anonymous function used to create implicit function
# That doesn't have any definition
# Most of the time, I use lambda functions with filter,reduce and map
# Used for higher order function

add_lambda = lambda x,y: x+y
print((lambda x,y:x-y)(4,5))
print(add_lambda(5,5))

# No Statements: As you mentioned earlier, lambda functions can only contain a single expression and cannot include statements like if, for, while, try, etc. This severely limits their complexity.
# Readability: You're right, readability can suffer, especially with complex expressions or multiple arguments. Named functions are generally preferred for anything beyond a very simple operation.
# No Docstrings or Annotations: Lambda functions cannot have docstrings (for documentation) or argument/return type annotations, which can make understanding the code more difficult.
# Limited Scope: While they can access variables in their surrounding scope (closures), they can't introduce new scopes in the same way as regular functions.
# No return Statement: Although they implicitly return the result of their single expression, you cannot use an explicit return statement.
# Debugging: Debugging can be trickier since lambda functions are anonymous and don't have a name to show up in tracebacks as clearly as regular functions.