a = int(input("Enter a number: "))

limit = a if a % 2 != 0 else a - 1  # For even 'a', take previous odd number
series = []

for i in range(limit):
    if i % 2 == 0:
        series.append(i + 1)

print(", ".join(map(str, series)))
