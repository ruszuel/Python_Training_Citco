import os
# from dal.contacts_dal import retrieve_contact
from bll.contact_bll import retrieve_contact

def display_contacts(source="json"):
    for record in retrieve_contact(source).get("contact", []):
        print(f"{record.get("name", '')} \t\t {record.get("contact_number")}")

display_contacts()