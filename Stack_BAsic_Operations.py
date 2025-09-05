from sys import maxsize #Python does not have a minsize, so we just use the minus sign to indicate the minsize , and we subtract 1 from it ecause , since we're using a list , index starts from 0'''

def CreateStack():
    stack = []
    return stack

def isEmpty(stack):
    return len(stack)==0

def push1(stack, item):
    stack.append(item)
    print(item , " Has been pushed into the stack")

def pop1(stack):
    if isEmpty(stack):
        return(-maxsize -1)
    else:
        stack.pop()
        print("The last element was popped out")

'''def display(stack):
    if isEmpty(stack):
        return(-maxsize -1)
    else:
        return(stack[len(stack)-1])'''



stack1 = CreateStack()
push1(stack1 , str(10))
push1(stack1 ,str(20))
push1(stack1 , str(30))
pop1(stack1)
