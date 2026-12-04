import numpy as np
from sympy import *
from sympy.abc import x
data = np.genfromtxt("input.csv", delimiter=",")

#Part A CSV
colAdata = data[:,0]
#Part A questions
f = colAdata[0]*cos(colAdata[1]*x+colAdata[2])+colAdata[3]*exp(-colAdata[4]*x)
#I will be rounding all of my answers to 3dp in order to increase readability while maintaining a high approximation
print(f"f(x) = {f}\n")
print(f"Answer to A)i. is {round(f.subs(x, 7),3)} to 3dp\n")
print(f"Answer to A)ii. is {diff(f,x,2)}\n")
print(f"Answer to A)iii. is {round(integrate(f,[x,pi,2*sqrt(10)]),3)} to 3dp\n")

#Part B CSV
A = data[:, 1:6]
#Part B questions
print(f"Answer to B)i. is \n{np.linalg.matrix_power(A,4)}\n")
print(f"Answer to B)ii. is {round(np.linalg.det(A),3)} rounded\n")
print(f"Answer to B)iii. is \n{np.round(np.linalg.inv(A),3)} rounded to 3dp\n")#Numpy round for each matrix

evalue, evector = np.linalg.eig(A)#2 variables for separate tuples
print(f"Answer to B)iv. is {np.round(evalue,3)}rounded to 3dp\n")
print(f"Answer to B)v. is \n{np.round(evector,3)}rounded to 3dp\n")
