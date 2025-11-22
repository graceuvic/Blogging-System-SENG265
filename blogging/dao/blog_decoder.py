from json import JSONDecoder
from blogging.blog import Blog

class BlogDecoder(JSONDecoder):
#JSON decoder to convert JSON str's into Blog objects, this decoder is used when reading blog data from a JSON file

    #Purpose: initialize the decoder with custom object_hook; Parameters: *args and **kwargs - passed to the base JSONDecoder
    def __init__(self, *args, **kwargs):

        super().__init__(object_hook=self.object_hook, *args, **kwargs)

    #Purpose: converts a dict representing Blog into a Blog object; Parameters: dct(dict) - dict representing Blog; Returns: dct(Blog) - if dict has '__type__' == 'Blog', otherwise the orig dict
    def object_hook(self, dct):

        if '__type__' in dct and dct ['__type__'] == 'Blog':

            return Blog(dct['id'], dct['name'], dct['url'], dct['email'])

        return dct
