# 1. Provide the sum of the following variables

num10 = 10
string8 = '8'
one = 1

# string8 is a string so 10 + '8' would crash, gotta int() it first
total = num10 + int(string8) + one
print("sum:", total)


# 2. Write a loop that will print only numbers divisible by 3 between 20 - 100

n = 20
while n <= 100:
    if n % 3 == 0:
        print(n)
    n += 1   # dont forget this or it loops forever


# 3. Find the class average given the following test scores

scores = [88, 84, 100, 92, 70, 76, 76, 84, 86, 98]

total_score = 0
for s in scores:
    total_score += s
avg = total_score / len(scores)
print("class average:", avg)
