import os
import requests

API_KEY = os.environ.get('PIXABAY_KEY') 


if not API_KEY:
    print("Définis la variable d'environnement PIXABAY_API_KEY.")
    exit(1)

def download_pixabay(query, filename, folder='images'):
    url = 'https://pixabay.com/api/'
    params = {
        'key': API_KEY,
        'q': query,
        'image_type': 'photo',
        'per_page': 3,
        'safesearch': 'true'
    }
    resp = requests.get(url, params=params).json()
    os.makedirs(folder, exist_ok=True)
    if resp.get('hits'):
        img_url = resp['hits'][0]['largeImageURL']  # on prend la première image trouvée
        r = requests.get(img_url)
        fname = os.path.join(folder, filename)
        with open(fname, 'wb') as f:
            f.write(r.content)
        print(f"Téléchargé {fname}")
    else:
        print(f"Aucune image trouvée pour {query}")

# Mapping entre sections HTML et mots-clés
images_map = {
    "hero.jpg": "organic vegetable basket",
    "amap.jpg": "community farm",
    "fonctionnement.jpg": "farmers market",
    "produits_legumes.jpg": "fresh vegetables",
    "produits_fruits.jpg": "organic fruits",
    "produits_pain.jpg": "bread bakery",
    "produits_fromage.jpg": "farm cheese",
    "producteur1.jpg": "farmer portrait",
    "producteur2.jpg": "organic farm",
    "tarifs.jpg": "seasonal vegetables basket",
    "contact.jpg": "farm table vegetables"
}

# Téléchargement automatique
for filename, query in images_map.items():
    download_pixabay(query, filename)


