# Take input from user
num = int(input("Enter a number: "))

rev = 0
count = 0

# Store original number
temp = num

# Loop to count digits and reverse the number
while temp > 0:
    rem = temp % 10
    rev = rem + (rev * 10)
    count = count + 1
    temp = int(temp / 10)

# Display results
print("\nTotal number of digits:", count)
print("Reverse of the number:", rev)
