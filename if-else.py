age = int(input())
if age >= 21:
    print("You are eligible to vote.")
elif age >= 13 and age <= 20:
    print("You are a teenager.")
elif age < 13 and age > 0:
    print("You are a child.")
elif age < 0:
    print("Invalid age entered.")
else:
    print("Invalid age entered.")
