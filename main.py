import re
import json
import requests
from API import API_KEY, BASE_URL
from add_product import dodaj_testowy_towar
from inforamation import dane_from_site
from delete_product import usun_produkty
from add_matka import add_matka

def main():
    table_matka = []
    dane_from_site(25357)

    #produkty_do_skasowania = [25371]     
    #usun_produkty(produkty_do_skasowania)
    with open('text.txt', 'r', encoding='utf-8') as file:
        text = file.read()
        odczyt = re.findall(r'"""(.*?)"""', text, re.DOTALL)
        for i in odczyt:
            table_matka.append(dodaj_testowy_towar(i))

    print(table_matka)
    add_matka(table_matka)


if __name__ == "__main__":
    print('Start program')
    main()