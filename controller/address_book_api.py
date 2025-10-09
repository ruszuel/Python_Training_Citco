from fastapi import APIRouter
from bll.contact_bll import ContactBll
from domain.contact import Contact
from domain.service_response import ServiceResponse
from util.logger import enable_logging, Logger

router = APIRouter(tags=["Contacts API"], prefix="/api/v1")
contact_bll = ContactBll("json")

@router.get("/contacts")
@enable_logging
def display_contacts()->ServiceResponse[list[Contact]]:
    response = ServiceResponse()
    try:
        response.data = contact_bll.retrieve_contacts()
    except Exception as ex:
        response.status_code = 500
        response.status_msg = str(ex)
    return response

@router.get("/contacts/search/{keyword}")
@enable_logging
def search_contact(keyword:str)->list[Contact]:
    return contact_bll.search_contact(keyword).get("contact",[])