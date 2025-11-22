from json import JSONEncoder
from blogging.blog import Blog

class BlogEncoder(JSONEncoder):
#JSON encoder to convert Blog objects to JSON str's, this encoder is used when saving blog data to JSON file

    #Purpose: defines how to serialize Blog objects to JSON; Parameters: obj - Object to encode; Returns: dict representing Blog if obj is a Blog, otherwise uses default JSON encoding
    def default(self, obj):
        #represent Blog as a dict with a type marker
        if isinstance(obj, Blog):

            return {"__type__": "Blog", "id": obj.id, "name": obj.name, "url": obj.url, "email": obj.email}

        return super().default(obj)
