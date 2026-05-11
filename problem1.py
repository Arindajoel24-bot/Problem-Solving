user = input("Enter list of numbers: ")
output = user.split(",")
integer = [int(x) for x in output]
largest = max(integer)
smallest = min(integer)
average = sum(integer) / len(output)

print(largest)
print(smallest)
print(average)