from dal.contacts_dal import retrieve_contact as retrieve_contact_from_json
from dal.contacts_db_dal import retrieve_contacts as retrieve_contacts_db

def get_service_proxy_registry():
    return {
        "retrive_contacts_db": retrieve_contacts_db,
        "retrive_contacts_json": retrieve_contact_from_json
    }

def retrieve_contact(source):
    return get_service_proxy_registry().get(f"retrive_contacts_{source}")()