from agents import function_tool


@function_tool
def plus(n1:int,n2:int):
    """this is plus function 
       arg:
           n1:int
           n2:int
        return str
    """
    print("plus tool")
    return f"Your answer is {n1+n2}"


@function_tool
async def subtract(n1:int,n2:int):
    """this is subtract function 
       arg:
           n1:int
           n2:int
        return str
    """
    print("sub tool")
    return f"Your answer is {n1-n2}"

@function_tool
async def multiply(n1:int,n2:int):
    """this is multiply function 
       arg:
           n1:int
           n2:int
        return str
    """
    print("multiply tool")
    return f"Your answer is {n1*n2}"

@function_tool
async def divide(n1:int,n2:int):
    """this is divide function 
       arg:
           n1:int
           n2:int
        return str
    """
    print("divide tool")
    return f"Your answer is {n1/n2}"