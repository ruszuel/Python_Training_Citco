from bll.contact_bll import ContactBll

class Contacts:
    def __init__(self, source="json"):
        self.contacts_bll = ContactBll(source)

    def display_contacts(self):
       self.__do_display_results(self.contacts_bll.retrieve_contacts().get("contact", []))

    def search_contact(self, keyword):
        self.__do_display_results(self.contacts_bll.search_contact(keyword).get("contacts", []))

    def __do_display_results(self, records):
        for record in records:
            print(f"{record.get("name", '')} \t\t {record.get("contact_number")}")