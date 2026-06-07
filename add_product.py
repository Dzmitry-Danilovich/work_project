import requests
import re
from API import API_KEY, BASE_URL

def znajdz_lub_utworz_wartosc_cechy(id_feature, wartosc_tekstowa):
    url = f"https://{BASE_URL}/api/product_feature_values"
    headers = {"Content-Type": "text/xml; charset=utf-8"}
    
    xml_value = f"""<?xml version="1.0" encoding="UTF-8"?>
    <prestashop xmlns:xlink="http://www.w3.org/1999/xlink">
        <product_feature_value>
            <id_feature>{id_feature}</id_feature>
            <custom>1</custom>
            <value>
                <language id="1"><![CDATA[{wartosc_tekstowa}]]></language>
            </value>
        </product_feature_value>
    </prestashop>"""
    
    try:
        response = requests.post(url, auth=(API_KEY, ''), headers=headers, data=xml_value.encode('utf-8'))
        if response.status_code == 201:
            id_value = re.search(r"<id><!\[CDATA\[(\d+)\]\]></id>", response.text).group(1)
            return id_value
    except Exception:
        pass
    return ""

def dodaj_testowy_towar(xml_dane):
    """Funkcja automatycznie wyciągająca cechy z wielolinijkowego XML i tworząca produkt"""
    url = f"https://{BASE_URL}/api/products"
    headers = {"Content-Type": "text/xml; charset=utf-8"}

    wzorzec = r"<product_feature>\s*<id>(\d+)</id>.*?<custom>\s*<language[^>]*>\s*<!\[CDATA\[(.*?)\]\]>"
    znalezione_cechy = re.findall(wzorzec, xml_dane, re.DOTALL)

    xml_product_features = "<product_features>"
    
    for id_feat, val in znalezione_cechy:
        val = val.strip()
        if not val:
            continue

        id_feature_value = znajdz_lub_utworz_wartosc_cechy(id_feat, val)
        
        if id_feature_value:
            xml_product_features += f"""
            <product_feature>
                <id>{id_feat}</id>
                <id_feature_value>{id_feature_value}</id_feature_value>
            </product_feature>"""
            
    xml_product_features += "</product_features>"

    xml_oczyszczony = re.sub(r"<product_features>.*?</product_features>", "", xml_dane, flags=re.DOTALL)
    xml_gotowy = xml_oczyszczony.replace("</associations>", f"{xml_product_features}</associations>")

    print("\n--- Tworzenie kompletnego produktu (POST) ---")
    try:
        xml_post = xml_gotowy.format(id_tag="")
        response = requests.post(url, auth=(API_KEY, ''), headers=headers, data=xml_post.encode('utf-8'))
        
        if response.status_code == 201:
            id_product = re.search(r"<id><!\[CDATA\[(\d+)\]\]></id>", response.text).group(1)
            print(f"🎉 SUKCES! Produkt dodany automatycznie z parametrami. ID: {id_product}")
            print(f"🔗 LINK: https://fabrykainstalacji.pl/admin330bu7tuw/index.php/sell/catalog/products/{id_product}")
            print("========================================================\n")
            return(id_product)
        else:
            print(f"❌ [BŁĄD POST] Status: {response.status_code}\n{response.text}")
            
    except Exception as e:
        print(f"💥 Błąd połączenia: {e}")