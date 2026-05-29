# 1. Write a Python script using a for loop and the range() function to iterate through the numbers from 1 up to and including 5.

# for num in range(1, 6):
#     if num % 2 == 0:
#         print(f"Number {num} is even.")
#     else:
#         print(f"Number {num} is odd.")

# 2. Write a Python script that uses a for loop to calculate the sum of all elements in the given list.

# list = [10, 20, 30, 40]
# total = 0

# for value in list:
#     total += value
#    print(f"Added {value}. Running total is {total}.")

#print("\n------------------------------")
# print(f"Total Sum: {total}")

# 3. Write a program that uses a for loop to iterate through the list student_names = ["Ram", "Hari", "Sita"] and prints a personalized message for each student in the format 'Hi [Name], your course approval is ready!'. Include the header ' --- Email Greetings Generated ---' before the loop.

# student_names = ["Ram", "Hari", "Sita"]
# print("-------Email Greetings Generated--------")
# for name in student_names:
#     print(f"Hi {name}, your course approval is ready")

# 4. write a program that iterates through the list of chapter page counts [45, 30, 50, 40] and (starting the count at 1) to print a message for each chapter in the format: 'Chapter [Number] has [Pages] pages.'. Include the header '--- Book Chapter Summary ---'."

# chapter_pages = [45, 30, 50, 40]
# print("--- Book Chapter Summary ---")
# for chapter_num, pages in enumerate(chapter_pages, start=1):
#     print(f"Chapter {chapter_num} has {pages} pages.")

# 5. Write a Python script to calculate the product (multiplication) of all numeric elements in a given list.

# numbers = [4, 5, 3, 2]
# product = 1
# for num in numbers:
#     product *= num
# print(f"Product of {numbers} is: {product}")

# 6. multiplication table of a given number. number= 11

# number=11
# for i in range(1,11):
#         print(f"{number} x {i} = {number * i}")

# 7. reverse a list given list = [3,2,1,4,5]


# my_list = [3, 2, 1, 4, 5]
# reversed_list = []
# for item in my_list:
#     reversed_list = [item] + reversed_list
# print(reversed_list)

# 8.  You have two lists of numbers, and you need to find out which numbers appear in both lists.

# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
# common_elements = []
# for num in list1:
#     if num in list2:
#         common_elements.append(num)
# print(f"Common elements: {common_elements}") 

# 9. Given list is lst=[1,2,3,4] but print 1 and 4 only 

# lst=[1,2,3,4]
# print(lst[0],lst[3])

# 10.  Write a that removes all vowels (a, e, i, o, u) from a string.

# Remove all vowels from a string

# text = input("Enter a string: ")
# result = ""
# for char in text:
#     if char.lower() not in "aeiou":
#         result += char
# print("String without vowels:", result)

# 11.  Write a program that counts the total number of vowels and consonants in a given sentence, ignoring spaces and special characters. 

# given input: 

# 'Loops are Fun'

# Count vowels and consonants in a sentence

# sentence = "Loops are Fun"

# vowels = 0
# consonants = 0
# for char in sentence.lower():
#     if char.isalpha():   
#         if char in "aeiou":
#             vowels += 1
#         else:
#             consonants += 1
# print(" vowels:", vowels)
# print(" consonants:", consonants)

# 12. Given list is [1,2,3,4,5] separate the elements into odd and even categories.

# numbers = [1, 2, 3, 4, 5]
# odd_numbers = []
# even_numbers = []
# for num in numbers:
#     if num % 2 == 0:
#         even_numbers.append(num)
#     else:
#         odd_numbers.append(num)
# print(f"Odd numbers: {odd_numbers}")
# print(f"Even numbers: {even_numbers}")


# 13. Write a program to determine whether a given number is a prime number.

# num = int(input("Enter a number: "))

# if num > 1:
#     for i in range(2, num):
#         if num % i == 0:
#             print(num, "is not a prime number")
#             break
#     else:
#         print(num, "is a prime number")
# else:
#     print(num, "is not a prime number")


# 14. Given list is [1,2,3,4,"a","b"] append each elements datatypes to separate lists.

# mixed_list = [1, 2, 3, 4, "a", "b"]
# integers = []
# strings = []
# for item in mixed_list:
#     if isinstance(item, int):
#         integers.append(item)
#     elif isinstance(item, str):
#         strings.append(item)
# print(f"Integers: {integers}")
# print(f"Strings: {strings}")

# 15. Python program that accepts a string and calculate the number of digits and letters

# input_string = input("Enter a string: ")
# digit_count = 0
# letter_count = 0
# for char in input_string:
#     if char.isdigit():
#         digit_count += 1
#     elif char.isalpha():
#         letter_count += 1
# print(f"Digits: {digit_count}")
# print(f"Letters: {letter_count}")

# 16. Python program to check the validity of username and password input by users

# valid_username = "admin"
# valid_password = "password123"
# username = input("Enter username: ")
# password = input("Enter password: ")
# if username == valid_username and password == valid_password:
#     print("Login successful!")
# else:
#     print("Invalid username or password!")

# 17. program to print the given number is odd or even

# number = int(input("Enter a number: "))
# if number % 2 == 0:
#     print(f"{number} is even")
# else:
#     print(f"{number} is odd")

# 18. factorial of a given number

# number = int(input("Enter a number: "))
# factorial = 1
# for i in range(1, number + 1):
#     factorial *= i
# print(f"Factorial of {number} is: {factorial}")

# 19. Print multiplication table of  1,2,3,4,5,6,7,8 

# for i in range(1, 9):
#     print(f"\nMultiplication table of {i}:")
#     for j in range(1, 11):
#         print(f"{i} x {j} = {i * j}")

# 20. Given list is lst=[1,2,3,4] but print 1 and 2 only

# list=[1,2,3,4]
# print(list[0],list[1])

# 21. Python program to calculate the sum of all the odd numbers within the given range.

# start = int(input("Enter starting number: "))
# end = int(input("Enter ending number: "))
# total = 0
# for num in range(start, end + 1):
#     if num % 2 != 0:
#         total += num
# print("Sum of odd numbers:", total)

# 22. Python program to calculate the sum of all the even numbers within the given range.

# start = int(input("Enter starting number: "))
# end = int(input("Enter ending number: "))
# total = 0
# for num in range(start, end + 1):
#     if num % 2 == 0:
#         total += num
# print("Sum of even numbers:", total)

# 23. Python program to count the space of a given string

# input_string = input("Enter a string: ")
# space_count = 0
# for char in input_string:
#     if char == ' ':
#         space_count += 1
# print(f"Number of spaces: {space_count}")

# 24. given list is [1,2,3,4] but expected output is [1,8,27,64]

# numbers = [1, 2, 3, 4]
# result = []
# for num in numbers:
#     result.append(num ** 3)
# print(result)

# 25. reverse of a string a="programming". 

# a = "programming"
# reverse = a[::-1]
# print(reverse)

# 26. Place a break statement in the for loop so that it prints from 0 to 7 only (including 7). Given range(50)

# for i in range(50):
#     print(i)
#     if i == 7:
#         break

# 27. Write a for loop that iterates through a string and prints every letter.

# input_string = "Hello"
# for letter in input_string:
#     print(letter)
    
# 28. Write a for loop which print "Hello!, " plus each name in the list. i.e.: "Hello!, Ram". Hint a=["ram","shyam",1,2] expected output:  Hello!ram Hello!shyam

# a = ["ram", "shyam", 1, 2]
# for item in a:
#     if isinstance(item, str):
#         print(f"Hello! {item}")

# 29. Using a for loop and .append() method append each item with a Dr. prefix to the lst. Hint a=["ram","shyam"] expected output:  ['Dr.ram', 'Dr.shyam','Dr.1','Dr.2']

# a = ["ram", "shyam"]
# result = []
# for item in a:
#     result.append(f"Dr.{item}")
# print(result)

# 30. Write a for loop which appends the square of each number to the new list.


# numbers = [1, 2, 3, 4, 5]
# square_list = []
# for num in numbers:
#     square_list.append(num ** 2)
# print(square_list)

# 31. Write a for loop using an if statement, that appends each number to the new list if it's positive. given lst1=[111, 32, -9, -45, -17, 9, 85, -10]

# lst1 = [111, 32, -9, -45, -17, 9, 85, -10]
# positive_list = []
# for num in lst1:
#     if num > 0:
#         positive_list.append(num)
# print(positive_list)

# 32. Write a Python program that prints all the numbers from 0 to 6 except 3 and 6. given list=[0,1,2,3,4,5,6]

# numbers = [0, 1, 2, 3, 4, 5, 6]
# for num in numbers:
#     if num != 3 and num != 6:
#         print(num)

# 33. Write a for loop which appends the type of each element in the first list to the second list.

# list1 = [1, "Hello", 3.5, True]
# list2 = []
# for item in list1:
#     list2.append(type(item))
# print(list2)

# 34. Use else block to display a message “Done” after successful execution of for loop.

# for i in range(5):
#     print(i)
# else:
#     print("Done")

# 35. Write a for loop statement to print the following series: 

# 105 98 -------7

# for num in range(105, 6, -7):
#     print(num, end=" ")

# 36. removal bad characters from the given string. Given bad_chars = [';', ':', '!', "*"], string = "py;th* o:n ! ;py * t*h:o !n".  Expected output = pythonpython

# bad_chars = [';', ':', '!', '*', ' ']
# string = "py;th* o:n ! ;py * t*h:o !n"
# result = ""
# for char in string:
#     if char not in bad_chars:
#         result += char
# print(result)
 
# 37. Python program to count the number of even and odd numbers from a series of numbers.  

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# even_count = 0
# odd_count = 0
# for num in numbers:
#     if num % 2 == 0:
#         even_count += 1
#     else:
#         odd_count += 1
# print(f"Even numbers: {even_count}")
# print(f"Odd numbers: {odd_count}")

# 38. Write a for loop to find the sum of all multiples of 3 or 5 below a given number range from 3 to 99.

# total = 0
# for num in range(3, 100):
#     if num % 3 == 0 or num % 5 == 0:
#         total += num
# print("Sum =", total)

            
# 39. Write a for loop to find the sum of even and odd numbers separately in a range from 1 to 100.

# even_sum = 0
# odd_sum = 0
# for num in range(1, 101):
#     if num % 2 == 0:
#         even_sum += num
#     else:
#         odd_sum += num
# print(f"Sum of even numbers (1-100): {even_sum}")
# print(f"Sum of odd numbers (1-100): {odd_sum}")

# 40. Given a list of numbers, use a loop to count how many times a specific number appears. 


# list1 = [10, 20, 10, 30, 10, 40, 50]
# target = 10
# count = 0
# for num in list1:
#     if num == target:
#         count += 1
# print("10 appears", count, "times")
