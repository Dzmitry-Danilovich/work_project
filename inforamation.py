import json
import requests

from API import API_KEY, BASE_URL
def dane_from_site(id_product):

    url = f"https://{BASE_URL}/api/products/{id_product}"
    
    parametry = {
        "output_format": "JSON"
    }

    odpowiedz = requests.get(url, auth=(API_KEY, ''), params=parametry)

    if odpowiedz.status_code == 200:
        dane_json = odpowiedz.json()
        
        print("[SUKCES] Dane pobrane pomyślnie:")
        

        with open("read_json.txt", 'w', encoding="utf-8") as file:
            file.write(json.dumps(dane_json, indent=4, ensure_ascii=False))
    else:
        print(f"[BŁĄD] Serwer zwrócił kod: {odpowiedz.status_code}")
        print("Treść błędu:", odpowiedz.text)