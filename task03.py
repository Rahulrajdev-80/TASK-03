# 1–10 Loop Tasks in One Code
#SECTION 01
# 1
for i in range(1, 51):
    print(i)

# 2
for i in range(2, 101, 2):
    print(i)

# 3
for i in range(1, 101, 2):
    print(i)

# 4
for i in range(1, 11):
    print("7 x", i, "=", 7*i)

# 5
total = 0
for i in range(1, 101):
    total += i
print(total)

# 6
for i in range(50, 0, -1):
    print(i)

# 7
count = 0
for i in range(1, 101):
    if i % 3 == 0:
        count += 1
print(count)

# 8
for i in range(1, 11):
    print(i*i)

# 9
for i in range(1, 11):
    print(i**3)

# 10
n = int(input())
for i in range(1, n+1):
    print(i)


# 11–15 While Loop Tasks
#SECTION 03

# 11
i = 1
while i <= 20:
    print(i)
    i += 1

# 12
n = int(input())
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print(fact)

# 13
num = int(input())
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10
print(rev)

# 14
num = int(input())
count = 0
while num > 0:
    num //= 10
    count += 1
print(count)

# 15
while True:
    s = input()
    if s == "stop":
        break    


# 16–20 Nested Loop Tasks
#SECTION 03

# 16
for i in range(1, 5):
    for j in range(i):
        print("*", end="")
    print()

# 17
for i in range(1, 5):
    for j in range(1, i+1):
        print(j, end="")
    print()

# 18
for i in range(1, 6):
    for j in range(1, 11):
        print(i*j, end=" ")
    print()

# 19
for i in range(3):
    for j in range(3):
        print(chr(65 + j), end=" ")
    print()

# 20
num = 1
for i in range(3):
    for j in range(3):
        print(num, end=" ")
        num += 1
    print()

 # 21–25 String Tasks 
 #SECTION 04

s = input()

# 21
count = 0
for i in s:
    count += 1
print(count)

# 22
vowels = "aeiouAEIOU"
v_count = 0
for i in s:
    if i in vowels:
        v_count += 1
print(v_count)

# 23
c_count = 0
for i in s:
    if i.isalpha() and i not in vowels:
        c_count += 1
print(c_count)

# 24
rev = ""
for i in s:
    rev = i + rev
print(rev)

# 25
if s == rev:
    print("Palindrome")
else:
    print("Not Palindrome")


# Section 5: String Slicing (26–30)

s = "HelloWorld"

print(s[:5])
print(s[-3:])
print(s[::-1])
print(s[::2])
print(s[1:-1])    


#Section 6: List Basics (31–35)
nums = [10, 20, 30, 40, 50]

# sum
total = 0
for i in nums:
    total += i
print(total)

# max
max_val = nums[0]
for i in nums:
    if i > max_val:
        max_val = i
print(max_val)

# min
min_val = nums[0]
for i in nums:
    if i < min_val:
        min_val = i
print(min_val)

# count
count = 0
for i in nums:
    count += 1
print(count)

# check element exists
x = int(input())
found = False
for i in nums:
    if i == x:
        found = True
        break

if found:
    print("Found")
else:
    print("Not Found")
   

#Section 7: List Operations (36–40)

nums = [10, 20, 30]

nums.append(40)
nums.append(50)
nums.append(60)
print(nums)

nums.insert(1, 15)
print(nums)

nums.remove(30)
print(nums)

rev = []
for i in nums:
    rev = [i] + rev
print(rev)

sorted_list = nums[:]
for i in range(len(sorted_list)):
    for j in range(i + 1, len(sorted_list)):
        if sorted_list[i] > sorted_list[j]:
            sorted_list[i], sorted_list[j] = sorted_list[j], sorted_list[i]
print(sorted_list)





