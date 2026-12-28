#strings are immutable
# when we did a.upper we are creating a copy of the original string
a = "!Harry!! !!!Harry!! !!!!!!"
print(len(a))
print(a.upper())
print(a.lower())
print(a.rstrip("!"))
print(a.replace("Harry","John"))
print(a.split(" "))
blogHeading = "introduction to jS"
print(blogHeading.capitalize())

str1 = "Welcome to the Console!!!"
print(str1.center(50))
print(len(str1.center(50)))
print(len(str1))

print(a.count("Harry"))

str1 = "Welcome to the Console !!!"
print(str1.endswith("!!!"))

str1 = "Welcome to the Console !!!"
print(str1.endswith("to", 4, 10))

str1 = "He's name is Dan. He is an honest man"
print(str1.find("ishh")) #-1
print(str1.find("is"))
# print(str1.index("ishh")) #error

str1 = "WelcometotheConsole"
print(str1.isalnum())
str1 = "Welcome00"
print(str1.isalpha())
str1 = "Welcome"
print(str1.isalpha())
str1 = "Welcome"
print(str1.islower())
str1 = "welcome"
print(str1.islower())

str1 = "Welcome"
print(str1.isprintable())
str1 = "Welcome\n"
print(str1.isprintable())

str1 = "                 " #using spacebar
str2 = "                    " #using Tab

print(str1.isspace())
print(str2.isspace())

str3 = "Welcome to the World"
print(str3.istitle())
str3 = "Welcome To The World"
print(str3.istitle())
str3 = "Welcome To The World"
print(str3.startswith("Welcome"))
str3 = "Welcome To The World"
print(str3.swapcase())

str1 = "His name is Dan. He is an honest man"
print(str1.title())