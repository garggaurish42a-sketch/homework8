number=int(input("Enter the number: "))
power=int(input("Enter the power: "))
result=1
for _ in range(power):
    result = result * number
print(f"answer is: {result}")