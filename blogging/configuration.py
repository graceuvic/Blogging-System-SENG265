
class Configuration():

    ''' configuration class for relevant persistence information '''
    #when True, the system autosaves changes to disk
    autosave=True
    #path to the file storing registered user info
    users_file = "blogging/users.txt"
    #path to JSON file storing blog data
    blogs_file = "blogging/blogs.json"
    #directory where individual blog post record files are stored
    records_path = "blogging/records"
    #file extension used for blog post record files
    records_extension = ".dat"


