class controller:
    dict = {"user": "blogging2025"}
    logged_in = False
    
    
    def login(u, p):
        if(logged_in == True):
            print("cannot login again while still logged in")
        elif(dict[u] == p):
            logged_in = True
        else:
            print("Incorrect user name or password.")

    def logout():
        if(logged_in == False):
            print("You must be logged in to logout")
        else:
            logged_in = True