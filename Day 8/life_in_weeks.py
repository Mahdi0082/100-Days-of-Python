def life_in_weeks(age):
    remaining = 90 - age
    rem_weeks = remaining * 52
    print(f'You have {rem_weeks} weeks left!')
age =int(input("Enter your age: "))
life_in_weeks(age)