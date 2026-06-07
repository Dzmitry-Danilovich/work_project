import requests
import re
from API import API_KEY, BASE_URL

def add_matka(tablica):
    product_bundle_tag = []
    url = f"https://{BASE_URL}/api/products"
    headers = {"Content-Type": "text/xml; charset=utf-8"}

    for i in tablica:
        product_bundle_tag.append(f"<product><id>{i}</id><quantity>1</quantity></product>")

    wkleic = "".join(product_bundle_tag)

    with open("matka.txt", 'r', encoding="utf-8") as file:
        xml_read = file.read()

    wynik = xml_read.replace("{product_bundle_tag}", wkleic)

    print("\n--- Tworzenie kompletnej matki (POST) ---")

    try:
        response = requests.post(url, auth=(API_KEY, ''), headers=headers, data=wynik.encode('utf-8'))

        if response.status_code == 201:
            id_product = re.search(r"<id><!\[CDATA\[(\d+)\]\]></id>", response.text).group(1)

            print(f"LINK: https://fabrykainstalacji.pl/admin330bu7tuw/index.php/sell/catalog/products/{id_product}")
            return id_product
        else:
            print(f"[BŁĄD POST] Status: {response.status_code}\n{response.text}")
            return None
            
    except Exception as e:
        print(f"💥 Błąd połączenia: {e}")
        return None