import numpy as np
data_type = [('name', 'S15'),('class', int),('height',float)]
students = np.array([('Alice', 1, 5.5), ('Bob', 2, 6.0), ('Charlie', 1, 5.8)], dtype=data_type)
print("Orginal array:")
print(students)
print("\nSorted by Height:")
print(np.sort(students, order='height'))
