score = 0

print("Simple Quiz\n")

print("1. What is the capital of India?")
print("A. Mumbai")
print("B. Delhi")
print("C. Chennai")
print("D. Kolkata")

ans = input("Your answer: ")

if ans == "B" or ans == "b":
    print("Correct!\n")
    score += 1
else:
    print("Wrong!\n")


print("2. Which language is this code written in?")
print("A. Java")
print("B. C")
print("C. Python")
print("D. PHP")

ans = input("Your answer: ")

if ans == "C" or ans == "c":
    print("Correct!\n")
    score += 1
else:
    print("Wrong!\n")


print("3. How many days are there in a week?")
print("A. 5")
print("B. 6")
print("C. 7")
print("D. 8")

ans = input("Your answer: ")

if ans == "C" or ans == "c":
    print("Correct!\n")
    score += 1
else:
    print("Wrong!\n")


print("4. Which device is used to input text?")
print("A. Monitor")
print("B. Keyboard")
print("C. Speaker")
print("D. Printer")

ans = input("Your answer: ")

if ans == "B" or ans == "b":
    print("Correct!\n")
    score += 1
else:
    print("Wrong!\n")


print("5. What is 2 + 2?")
print("A. 3")
print("B. 4")
print("C. 5")
print("D. 6")

ans = input("Your answer: ")

if ans == "B" or ans == "b":
    print("Correct!\n")
    score += 1
else:
    print("Wrong!\n")


print("Quiz Finished!")
print("Your Score:", score, "/ 5")
