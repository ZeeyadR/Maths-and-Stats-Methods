from sympy import *
from sympy.abc import x
f = sin(x**2+3)-exp(x)-6*x**2+5*x**3+4#Rearrange formula to get in form f(x) = 0
"""
Newton Raphson formula
newapprox = oldapprox - f(x)/f'(x)
"""
def newton_raphson(start,f):
    accuracy = False
    previous_value = float(start)
    fdiff = diff(f,x)
    iteration = 1
    while accuracy == False:
        if iteration >= 100:
            return None
            #This is to stop values which don't converge to a root
        new_value = previous_value - (f.subs(x,previous_value)/fdiff.subs(x,previous_value))
        if round(new_value,3) == round(previous_value,3):
            accuracy = True
            root = new_value
            return round(root,3)#Finding solutions to 3dp as it is reasonably accurate whilst not taking too much time to complete
        else:
            iteration += 1
            previous_value = new_value
roots = []#Empty list which will gain roots in loop
for i in range(-10,10):
    if newton_raphson(i,f) == None:
        pass
    else:
        solution = newton_raphson(i,f)
        if solution in roots:#Prevents convergence to same root from different starting points
            pass
        else:
            roots.append(solution)
print(f"The roots for Q2 are :{roots} rounded to 3dp")
