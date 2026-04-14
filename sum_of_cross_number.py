user = input("Enter the number for their cross sum: ")

sum = 0
for digit in user:
    sum = sum + int(digit)

print(f"Cross sum of {user} = {sum}")
