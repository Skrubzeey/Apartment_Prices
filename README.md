🏠 Apartment Price Prediction in Poland

Projekt poświęcony analizie rynku nieruchomości w Polsce oraz budowie modeli uczenia maszynowego do przewidywania cen mieszkań na podstawie ich cech i lokalizacji.

📌 Cel projektu

Głównym celem projektu jest opracowanie modelu regresyjnego przewidującego ceny ofertowe mieszkań na polskim rynku nieruchomości.

Projekt obejmuje:

eksploracyjną analizę danych (EDA),

przygotowanie i czyszczenie danych,

analizę czynników wpływających na ceny mieszkań,

budowę i porównanie modeli predykcyjnych,

ocenę jakości predykcji,

interpretację wyników i identyfikację najważniejszych cech.

📊 Źródło danych

Dane pochodzą ze zbioru Apartment Prices in Poland – Kaggle.

W projekcie wykorzystywane są przede wszystkim pliki apartments_pl_YYYY_MM.csv, reprezentujące miesięczne snapshoty ofert sprzedaży mieszkań w Polsce.

Łącznie analizowanych jest 11 plików CSV.

Dane mają charakter ofertowy, dlatego przewidywane wartości należy interpretować jako ceny ofertowe, a niekoniecznie ceny transakcyjne.

🗂️ Struktura projektu

apartment-price-prediction/
│
├── data/
│   ├── raw/                  # Oryginalne pliki CSV
│   └── processed/            # Dane po przetworzeniu
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_preprocessing.ipynb
│   ├── 03_feature_engineering.ipynb
│   └── 04_modeling_and_evaluation.ipynb
│
├── src/
│   ├── data/                 # Wczytywanie i przygotowanie danych
│   ├── features/              # Inżynieria cech
│   └── models/                # Trenowanie i ewaluacja modeli
│
├── models/                    # Wytrenowane modele

🔍 Zakres analizy
TBC

🛠️ Technologie
TBC

🚀 Uruchomienie projektu
TBC
├── reports/                   # Wykresy i wyniki analiz
├── requirements.txt
└── README.md
