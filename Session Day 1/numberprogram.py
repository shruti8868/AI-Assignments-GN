'''the number range from 1 to 50, we need to find
1) print even numbers
2) sum of total of even numbers
3) count of even numbers
4) print odd numbers
5)sum of total of odd numbers
6)count of odd numbers
7)average of odd numbers
8)count of all numbers
list out even and odd differently'''

sum_even = 0
count_even = 0
sum_odd = 0
count_odd = 0
for i in range(1,51):
    if (i%2==0):
        print(i)
        sum_even += i
        count_even += 1
    
    else:
        print(i)
        sum_odd += i
        count_odd += 1
print("Sum of even numbers:", sum_even)
print("Count of even numbers:", count_even)
print("Sum of odd numbers:", sum_odd)
print("Count of odd numbers:", count_odd)
print("Average of odd numbers:", sum_odd / count_odd if count_odd > 0 else 0)