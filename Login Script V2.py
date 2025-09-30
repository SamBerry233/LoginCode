username = input('Please enter your username: ')
password = input ('Please enter your password: ')
Attempts = 0
Access = 0
def RetryAccess():
    global username, password
    username = input ('Please enter your username: ')
    password = input ('Please enter your password: ')
    VerifyAccess()
def VerifyAccess():
    global Attempts, Access, username, password
    Attempts = Attempts + 1
    if username == 'admin' and password == 'passwd':
        Access = 1
        print('Access granted.')
    elif username == 'admin':
        Access = 0
        print('Access denied. Reason: incorrect password.')
        print('Please retry login.')
        print("Attempts: ", Attempts)
        RetryAccess()
    elif password == 'passwd':
        Access = 0
        print ('Access denied. Reason: incorrect username.')
        print ('Please retry login.')
        print("Attempts: ", Attempts)
        RetryAccess()
    else:
        Access = 0
        print ('Access denied. Reason: incorrect login details.')
        print ('Please retry login.')
        print("Attempts: ", Attempts)
        RetryAccess()

VerifyAccess()
