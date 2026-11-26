name="Luke"
age=10
is_student=True
weight=30.4

print("Name:", name)
print("Is a student:", is_student)
print("Age:", age)
print("Weight:", weight)

print("Type of Name:", type(name))
print("Type of Is a Student:", type(is_student))
print("Type of Age:", type(age))
print("Type of Weight:", type(weight))

print("After type casting")
age=str(age)
print("Type of Age:", type(age))

print("After type casting")
is_student=int(is_student)
print("Type of Is Student:", type(is_student))

print("After type casting")
weight=bool(weight)
print("Type of Weight:", type(weight))

print("After type casting")
name=str(name)
print("Type of Name:", type(name))