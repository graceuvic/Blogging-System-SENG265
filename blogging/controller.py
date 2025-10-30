class Controller:
    def __init__(self):

        self.dict = {"user": "blogging2025"}
        self.blogs = {}
        self.logged_in = False   
    
    def login(self,u, p):
        if(self.logged_in == True): #Already logged in
            return False
        elif(u not in self.dict): #User not found
            return False
        elif(self.dict[u] == p): #Correct user and password
            self.logged_in = True
            return True
        else:
            return False

    def logout(self):
        if(self.logged_in == False):
            return False
        else:
            self.logged_in = False
            return True