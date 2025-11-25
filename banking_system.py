users = {
    "mohamed":["1234",2000],
    "hassan": ["45425",3000]
}


def pull(username,amount):
    user_balance = users[username][1]
    if amount > user_balance:
        print("sorry no enough balance")
    else:
        users[username][1] -= amount

def put(username,amount):
    users[username][1] += amount
    
def display(username):
    print(users[username][1])


while True :
    ##login or register
    print("[1]login")
    print("[2]register")
    login_reg = input("login or register 1/2")
    if login_reg == '1':
        username = input("set username: ")
        password = input("set the password")
        if username in users.keys():
            if password == users[username][0]:
                print("login done")
                contin = 'y'
                while contin == 'y':
                    ##1- put money 2-pull money 3- display balance
                    print("[1]put money")
                    print("[2]pull money")
                    print("[3]display balance")

                    service = input("select your option 1/2/3: ")

                    if service == '1':
                        amount = float(input("set mony you want to put in your account: "))
                        put(username,amount)
                    elif service == '2':
                        amount = float(input("set amount you want to pull: "))
                        pull(username, amount)
                    elif service =='3':
                        display(username)
                    else:
                        print("please choose valid option: ")

                    contin = input("do you want anything y/n: ")

                    if contin == 'n':
                        print("thanks for your time")

        else:
            print("wrong username or password")  

    elif login_reg == '2':
        newusername = input("set your username: ")
        newpassword = input("set your new password: ")
        newbalance = float(input("set your balance: "))
        users[newusername] = [newpassword,newbalance]
