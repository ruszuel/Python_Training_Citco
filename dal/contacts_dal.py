from util.file_util import read_json_as_dict

def retrieve_contact():
   return read_json_as_dict("contact.json")