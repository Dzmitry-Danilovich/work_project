import json
import requests
from API import API_KEY, BASE_URL

def usun_produkty(lista_id):
    print("--- ROZPOCZYNAM CZYSZCZENIE BAZY ---")
    
    for produkt_id in lista_id:
        url = f"https://{BASE_URL}/api/products/{produkt_id}"
        
        try:
            response = requests.delete(url, auth=(API_KEY, ''))

            if response.status_code == 200:
                print(f"Produkt {produkt_id} został permanentnie usunięty z bazy.")
            elif response.status_code == 404:
                print(f"Produkt {produkt_id} nie został znaleziony (może już nie istnieje).")
            else:
                print(f"[BŁĄD] Serwer zwrócił kod {response.status_code} dla ID {produkt_id}.")
                print("Treść odpowiedzi:", response.text)
                
        except Exception as e:
            print(f"💥 Błąd połączenia przy ID {produkt_id}: {e}")
            
    print("\n--- CZYSZCZENIE ZAKOŃCZONE ---")