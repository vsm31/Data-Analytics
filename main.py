# import numpy as np
# print("Hello World")
# name = "Shlok"
# surname = "Damundre"
# print(name + surname)
# a=12
# b=4
# add=a+b
# sub=a-b
# mul=a*b
# div=a/b
# print(add)
# print(sub)
# print(mul)
# print(div)
# a=int(input("Enter value of a:"))
# b=int(input("Enter value of b:"))
# add=a+b
# print(add)

# print("string example")
# string1="hello world"
# string2="hello pyhton"
# print(type(string1))
# print(string1,"\n")
# print(string1+string2)
# print(string1*3)
# print("list example")
# list1=[1,2,"hello",True]
# print(list1,"\n")
# print(type(list1))
# print(list1+list1)
# print(list1*3)
# list1[1]="world"
# print("Array Example")
# array = np.array([1,2,3])
# print(type(array))
# print(array[1])
# print(array,"\n")
# print("dictionary example")
# dict={"name":"XYZ","age":19,"city":"mumbai"}
# print(dict,"\n")
# print(type(dict))
# print([dict["name"]])
# dict[1]="AI & ML"
# print(dict)
# print("set example")
# set={1,2,3,4}
# print(set,"\n")
# set.add(10)
# set.remove(2)
# print(set)
# print("tuple example")
# tuple=(1,"two",True)
# print(tuple,"\n")
# print(type(tuple))
# print(tuple[1:3])
# print(tuple[-1])
# print("*****control statement****")
# x=int(input("enter value of x:\n"))
# if x > 0:
#  print("x is positive")
# elif x == 0:
#     print("x is zero")
# else:
#     print("x is negative")
# print("\nWhile loop example")
# while x > 0:
#  x -= 1
#  print(x)
# print("\nBreak and Continue Example")
# for i in range(20):
#  if i == 5:
#     break
#  if i % 2 == 0:
#      continue
#  print(i)

def findLocalMaxima(n, arr):
    mx = []

    # Check the first element
    if arr[0] > arr[1]:
        mx.append(0)

    # Check for local maxima in the middle of the array
    for i in range(1, n - 1):
        if arr[i - 1] < arr[i] > arr[i + 1]:
            mx.append(i)

    # Check the last element
    if arr[n - 1] > arr[n - 2]:
        mx.append(n - 1)

    # Print the points of local maxima
    if len(mx) > 0:
        print("Points of Local Maxima are:", end=' ')
        print(mx)
    else:
        print("There are no points of Local maxima.")

# Main block
if __name__ == '__main__':
    n = 9
    arr = [10, 10, 15, 14, 13, 25, 5, 4, 3]
    findLocalMaxima(n, arr)
