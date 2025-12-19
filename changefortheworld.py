
n = int(input())

values = []
for i in range(n):
    values.append(input())

for i in range(n):
    original_value = values[i]
    curr = values[i][1: ]
    curr = float(curr)
    curr *= 100
    curr = int(curr)

    quarters = curr // 25 
    curr %= 25
    dimes = curr // 10
    curr %= 10
    nickels = curr // 5
    curr %= 5
    pennies = curr 
    print(original_value)
    print(f'Quarters={quarters}')
    print(f'Dimes={dimes}')
    print(f'Nickels={nickels}')
    print(f'Pennies={pennies}')