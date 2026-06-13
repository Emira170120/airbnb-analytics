import urllib.request
import os

os.makedirs("seeds", exist_ok=True)

files = {
    "seeds/hosts.csv": "https://logbrain-datasets.s3.eu-west-1.amazonaws.com/airbnb/hosts.csv",
    "seeds/reviews.csv": "https://logbrain-datasets.s3.eu-west-1.amazonaws.com/airbnb/reviews.csv",
    "seeds/listings.csv": "https://logbrain-datasets.s3.eu-west-1.amazonaws.com/airbnb/listings.csv",
    "seeds/seed_full_moon_dates.csv": "https://logbrain-datasets.s3.eu-west-1.amazonaws.com/airbnb/seed_full_moon_dates.csv",
}

for path, url in files.items():
    print(f"Téléchargement de {path}...")
    urllib.request.urlretrieve(url, path)
    print(f"✓ {path} téléchargé")

print("\nTous les fichiers sont téléchargés !")