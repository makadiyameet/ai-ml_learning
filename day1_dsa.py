#Part[1]: this is array in DSA


numbers = [10, 20, 30, 40, 50]


#this will insert data at last in arrey
numbers.append(60)
print(f"numbers are: {numbers}")

#at which position i have to enter specific character
numbers.insert(2, 5)
print(f"numbers are: {numbers}")


#for remove specific data in arrey

numbers.remove(30)
print(f"numbers are: {numbers}")

#it will delete last data in array

numbers.pop()
print(f"numbers are: {numbers}")

fruits = ["Apple", "Banana", "Orange", "Mango"]
print(fruits[0])
print(fruits[-1])
fruits.append("Grapes")
print(fruits)
fruits.remove("Banana")
print(fruits)




#Part[2]: this is array in DSA

word = "Artificial"
print(word[0])
print(word[-1])
print(word[0:5])
print(len(word))
print(word[::-1])

#Part[3]: Easy LeetCode Problems

#Problem 1: Two Sum (Very Famous)



# First: Brute Force (O(n²)) using nested loops. It teaches you how to compare every pair and builds your DSA thinking.

nums = [2, 7, 11, 15]
target = 9

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            print([i,j])


#this will work but if you have small data set or if you are able to chack manually but it is not optimal solution
print(sum([nums[0],nums[1]]))
print(nums[0]+nums[1])

# Optimized Solution (Interview Level)

# Later, you'll learn a much faster solution using a dictionary (hash map).



# Later: Hash Map (O(n)) optimization. Once you learn dictionaries in Python, you'll understand why it's much faster.

nums = [2, 7, 11, 15]
target = 9
seen = {}