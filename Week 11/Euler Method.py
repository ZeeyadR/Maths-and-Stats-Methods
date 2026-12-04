import matplotlib.pyplot as plt
import numpy as np
from sympy import *
from sympy.abc import x, y

def f(x,y):
    return 2*x**2*y
x0 = 0
y0 = 1
step_num = 20
step_size = 0.05
current_x = x0
current_y = y0
x_list = [x0]
#This is approximated list values
y_list = [y0]
for i in range(0,step_num):
    new_x = current_x + step_size
    new_y = current_y + step_size*f(current_x,current_y)
    current_x = new_x
    current_y = new_y
    x_list.append(current_x)
    y_list.append(current_y)

plt.title("Euler's Method exercise")
plt.xlabel("x values")
plt.ylabel("y values")
plt.plot(x_list,y_list,label="Euler approximation")#Label is description which appears in key




#Correction of 2/5 to 2/3
def fy(x):
    return np.exp((2/3)*x**3)
exact_y_list = []#Uses exact y values and plots them against same x values to compare approx with actual
for j in x_list:
        exact_y_list.append(fy(j))
plt.plot(x_list,exact_y_list,label="Exact Solution")
plt.legend()#This loads key for both labels
plt.show()
percentage_error = 100 * ((y_list[-1]-exact_y_list[-1])/exact_y_list[-1])#Last data point is at x = 1
print(f"The % error is: {percentage_error} at x = 1")
