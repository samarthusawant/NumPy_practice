import numpy as np

# create one dimentional array
marks = np.array([10,25,56,78,32])
print(marks)

# create a two dimentional array
marks = np.array
([[15,43,44,75,72],[15,43,44,75,72],[15,43,44,75,72],[15,43,44,75,72],[15,43,44,75,72]])
print(marks)

# understand the properties of an array
print(marks.ndim)
print(marks.shape)
print(marks.size)
print(marks.dtype)

# indexing and slicing array
print(marks[0]) #marks of first student
print(marks[:,1]) #marks of second subject
print(marks[1,2]) #marks of second and third subject
print(marks[0:2,:]) #marks of first two students


# array function
print(np.zeros((3,3)))
print(np.ones((2,4)))
print(np.arrange(1,11))
print(np.linspace(0,100,5))

#mathematical operations
print(marks + 5)
print(marks * 2)
print(marks - 10)
print(marks / 2)

#aggregation Function
print(marks.sum())
print(marks.mean())
print(marks.min())
print(marks.max())

#Axis operation
print(marks.mean(axis=0)) #subject-wise avarage
print(marks.mean(axis=1)) #student-wise avarage

