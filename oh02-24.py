print("Hello World")

age = 25
year = 2026

"My name is Monika and I am 21 years old and the year is 2024"

# operators (+, -, *, /, %, **)
# Addition
print(age+5)
# Subtraction
print(age-5)
# multiplacation
print(age*3)
# division
print(age/4)
# remainder
print(age%4)
# power to
print(age**2)

# String - single quotes vs double quoutes = same thing
name = "Colton"
otherName = 'Colton'

sentence = 'This is a sentence'
doYouLikeCottageCheese = "I don't like cottage cheese. 42. True."

print(name)
print(otherName)
print(sentence)
print(doYouLikeCottageCheese)

# Lists 
coltonsGradesInSchool = ["A", "D", "D-", "C-", "F", "D+"]
coltonsGradesInSchool.append("B+")
print(coltonsGradesInSchool)
coltonsGradesInSchool.append("D-")
print(coltonsGradesInSchool)

# Dictionary
student = {
    "name": "Qasmi",
    'age': 20,
    "favoriteActivity": "Jamming to sick beats",
    'FavoriteSoda': "Dr. Pepper",
    "Grades": ["A+", "A+", "A+"]
}

student1 = {
    "name": "Vasantha",
    'age': 20,
    "favoriteActivity": "Ice Skating",
    'FavoriteSoda': "Sprite?",
    "Grades": ["A+", "A+", "A+"]
}

print(student)
# print(student["FavoriteSoda"])
# print(student["favoriteActivity"])
# print(student1["favoriteActivity"])

# For loops
# for eachElement in range(1, 11): print(eachElement)
# shorthand for loop
for i in range(1, 11): print(i)

# for eachGrade in coltonsGradesInSchool: print(eachGrade)
for i in coltonsGradesInSchool: print(i)
# for applesComicsBoomerang in coltonsGradesInSchool: print(applesComicsBoomerang)

# for eachElement in range(1, 21):
#     if eachElement % 2 == 0:
#         print(eachElement)

for i in range(1, 21):
    if i % 2 == 0:
        print(i)

numbers = [1, 56, 85, 32]

total = 0
for num in numbers:
    total += num
    print("The total sum of numbers is: ", total)

for i in range(5, 0, -1):
    print(i)

names = ["Colton", "Qasmi", "Mesganaw", "Vasantha", "Selam", "Hima", "Monika", "Yamrot", "Lucky"]

for name in names:
    if len(name) >= 6:
        print(name)

for num in numbers:
    if num % 2 == 0:
        print(num, " is even")
    else:
        print(num, " is odd")