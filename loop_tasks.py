# loop_tasks.py

# 1. Print numbers from 1 to 100 using for loop
for i in range(1, 101):
    print(i)

print("----------")

# 2. Countdown using while loop
count = 5
while count > 0:
    print(count)
    count -= 1

print("----------")

# 3. break example
for i in range(1, 10):
    if i == 5:
        break
    print("Break example:", i)

print("----------")

# 4. continue example
for i in range(1, 6):
    if i == 3:
        continue
    print("Continue example:", i)

print("----------")

# 5. Iterate over string
word = "Python"
for char in word:
    print(char)

print("----------")

# 6. Multiplication table
num = 5
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

print("----------")

# 7. range with steps
for i in range(0, 21, 2):
    print("Even:", i)

print("----------")

# 8. Loop with condition
for i in range(1, 11):
    if i % 2 == 0:
        print(i, "is Even")
    else:
        print(i, "is Odd")
