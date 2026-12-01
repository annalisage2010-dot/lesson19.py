n = 4
guess = input("Total of 1+2+3+4=")

input("Formula one: calculation. Please enter to run")
total = n*(n+1)//2

print("total=", total, "steps=1")
input("Loops: Add one student at a time. Please enter to run")
total =0
for student in range(1, n+1):
    total += student
print("total=", total, "steps=", n)

input("Double Loops: Counts every single point. Please enter to run")
total = 0
steps = 0
for student in range(1, n+1):
   for point in range(1, student+1):
    total += 1
    steps += 1 
print("total=", total, "steps=", steps, "your guess was:", guess)
