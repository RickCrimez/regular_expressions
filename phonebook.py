from pprint import pprint
import csv
import re

# читаем адресную книгу в формате CSV в список contacts_list
import csv
with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)
pprint(contacts_list)

# TODO 1: выполните пункты 1-3 ДЗ
def process_contacts(contacts_list):
    processed_contacts = []
    for contact in contacts_list:
        name_parts = ' '.join(contact[:3]).split()
        lastname = name_parts[0] if len(name_parts) > 0 else ''
        firstname = name_parts[1] if len(name_parts) > 1 else ''
        surname = name_parts[2] if len(name_parts) > 2 else ''

        new_contact = [
            lastname,
            firstname,
            surname,
            *contact[3:]
        ]
        processed_contacts.append(new_contact)

    phone_pattern = re.compile(
        r'(\+7|8)\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(\s*\(?(доб\.?)\s*(\d+)\)?)?'
    )

    for contact in processed_contacts:
        if len(contact) > 5 and contact[5]:
            phone = contact[5]
            match = phone_pattern.search(phone)
            if match:
                formatted_phone = f"+7({match.group(2)}){match.group(3)}-{match.group(4)}-{match.group(5)}"
                if match.group(7) and match.group(8):
                    formatted_phone += f" доб.{match.group(8)}"
                contact[5] = formatted_phone

    unique_contacts = {}
    for contact in processed_contacts:
        key = (contact[0], contact[1])
        if key in unique_contacts:
            existing_contact = unique_contacts[key]
            for i in range(len(contact)):
                if contact[i] and not existing_contact[i]:
                    existing_contact[i] = contact[i]
        else:
            unique_contacts[key] = contact.copy()

    return list(unique_contacts.values())

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

processed_contacts = process_contacts(contacts_list)

# TODO 2: сохраните получившиеся данные в другой файл
# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  datawriter.writerows(processed_contacts)