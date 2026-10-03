def check_age(age):
    if age < 0:
        raise ValueError("age cannot be negative")
    return age

def show_age(age):
    print("Age is", check_age(age))

show_age(15)
show_age(-5)
