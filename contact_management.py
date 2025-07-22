import json

class Contacts():
    contact_list={}
    def __init__(self,Cname,Cnumber):
        self.contact_name=Cname
        self.contact_number=Cnumber
        Contacts.contact_list[Cname]=Cnumber

    def change_contact_info(self,NewName,NewNumber):
        Contacts.contact_list[NewName]=Contacts.contact_list.pop(self.contact_name)
        Contacts.contact_list[self.contact_name]=NewNumber
        self.contact_name=NewName
        self.contact_number=NewNumber
        print(f" contact {self.contact_name} updated to {NewName} with number:{NewNumber}")

    def __del__(self):
        Contacts.contact_list[self.contact_name]

        
    def show_number(self):
        print(self.contact_number)
        
        
c1=Contacts("sara","09837498797")
c2=Contacts("mahdi","0965554444")
c3=Contacts("ahmad","0988437535")
c4=Contacts("mohammad","0933545464")
c5=Contacts("karim","0978879999")

def show_contacts():
    return Contacts.contact_list

def delete_contacts():
    Contacts.contact_list.clear()
    print("All of your contacts are gone now!")

def contacts_export():
    json_object=json.dumps(Contacts.contact_list,indent=4)
    with open("contacts.json","w") as outfile:
        outfile.write(json_object)
        
def contacts_import():
    with open("contacts_import.json","r") as openfile:
        json_object=json.load(openfile)
        a=dict(json_object)
        Contacts.contact_list.update(a)   
        contacts_export()     
        

contacts_import()
print(show_contacts())