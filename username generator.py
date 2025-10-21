def existingUsers(username):
    """
    This is a placeholder function.
    In the real system, it would check a database or list
    of existing usernames and return:
        True  → if the username is unique (does not exist)
        False → if the username already exists
    """
    existing_list = ["BanksR1", "SmithJ1", "JonesA1"]
    return username not in existing_list


def createUsername():
    firstName = input("Enter employee's first name: ")
    surname = input("Enter employee's surname: ")

    number = 1
    username = surname + firstName[0] + str(number)

    
    while not existingUsers(username):
        number += 1
        username = surname + firstName[0] + str(number)

    print("Username is Unique")
    print("Assigned Username:", username)



createUsername()
