# 1. Provide the sum of the following variables

num10 = 10
string8 = '8'
one = 1

# string8 is a str so it needs to be turned into an int first
total = num10 + int(string8) + one
print(total)   # 19


# 2. Write a loop that will print only numbers divisible by 3 between 20 - 100

n = 20
while n <= 100:
    if n % 3 == 0:
        print(n)
    n += 1


# 3. Find the class average given the following test scores

scores = [88, 84, 100, 92, 70, 76, 76, 84, 86, 98]

running_total = 0
for s in scores:
    running_total += s
average = running_total / len(scores)
print(average)   # 85.4
