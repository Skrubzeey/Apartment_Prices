# 🏠 Apartment Price Prediction in Poland

Projekt poświęcony analizie rynku nieruchomości w Polsce oraz budowie modeli uczenia maszynowego do przewidywania cen mieszkań na podstawie ich cech i lokalizacji.

## 📌 Cel projektu

Głównym celem projektu jest opracowanie modelu regresyjnego przewidującego ceny ofertowe mieszkań na polskim rynku nieruchomości.

Projekt obejmuje:
- eksploracyjną analizę danych (EDA),
- przygotowanie i czyszczenie danych,
- analizę czynników wpływających na ceny mieszkań,
- budowę i porównanie modeli predykcyjnych,
- ocenę jakości predykcji,
- interpretację wyników i identyfikację najważniejszych cech.

## 📊 Źródło danych

Dane pochodzą ze zbioru [Apartment Prices in Poland – Kaggle](https://www.kaggle.com/datasets/krzysztofjamroz/apartment-prices-in-poland).

W projekcie wykorzystywane są przede wszystkim pliki `apartments_pl_YYYY_MM.csv`, reprezentujące miesięczne snapshoty ofert sprzedaży mieszkań w Polsce.

Łącznie analizowanych jest **11 plików CSV**.

Dane mają charakter ofertowy, dlatego przewidywane wartości należy interpretować jako ceny ofertowe, a niekoniecznie ceny transakcyjne.

## 🗂️ Struktura projektu

```text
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
├── reports/                   # Wykresy i wyniki analiz
├── requirements.txt
└── README.md
```

## ⚠️ Istotne założenia
TBC

## 🛠️ Technologie
Planowany stos technologiczny:

- Python
- pandas, NumPy
- Matplotlib, Seaborn
- scikit-learn
- XGBoost / CatBoost
- Jupyter Notebook
- Docker Compose
- Jenkins

## 🚀 Uruchomienie projektu
TBC
## 📚 Referencje

- [Apartment Prices in Poland – Kaggle](https://www.kaggle.com/datasets/krzysztofjamroz/apartment-prices-in-poland)
- [Apartment for Sale in Poland – Data Analysis](https://www.kaggle.com/code/krzysztofjamroz/apartment-for-sale-in-poland-data-analysis)

## ⚙️ Konfiguracja środowiska

### Wymagania

- Python w wersji zgodnej z konfiguracją projektu Kedro.
- Git.
- pip.

### 1. Sklonuj repozytorium

```bash
git clone <URL_REPOZYTORIUM>
cd apartment-price-prediction
```

### 2. Utwórz środowisko wirtualne

```bash
python -m venv .venv
```

Aktywuj środowisko.

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```cmd
.venv\Scripts\activate.bat
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Zainstaluj zależności

Zaktualizuj pip:

```bash
python -m pip install --upgrade pip
```

Zainstaluj zależności projektu:

```bash
python -m pip install -r requirements.txt
```

Jeśli repozytorium zawiera plik `requirements-dev.txt`, zainstaluj również narzędzia deweloperskie:

```bash
python -m pip install -r requirements-dev.txt
```

Plik `requirements-dev.txt` powinien zawierać narzędzia takie jak `pre-commit`, `ruff` i `black`, jeśli są używane w projekcie.

### 4. Skonfiguruj pre-commit

Zainstaluj lokalne hooki Git:

```bash
pre-commit install
```

Uruchom wszystkie kontrole dla plików w repozytorium:

```bash
pre-commit run --all-files
```

Hooki będą automatycznie uruchamiane przed kolejnymi commitami.

### 5. Sprawdź konfigurację Kedro

Wyświetl informacje o projekcie:

```bash
kedro info
```

Jeśli pipeline'y zostały już zdefiniowane, możesz uruchomić przetwarzanie danych:

```bash
kedro run
```

### 6. Przygotuj dane

Pobierz zbiór [Apartment Prices in Poland – Kaggle](https://www.kaggle.com/datasets/krzysztofjamroz/apartment-prices-in-poland).

Umieść 11 plików `apartments_pl_YYYY_MM.csv` w katalogu:

```text
data/01_raw/
```

Katalogi i ścieżki powinny być zgodne z konfiguracją w `conf/base/catalog.yml`.

### 7. Praca z Git

Pracuj na osobnym branchu dla każdego zadania:

```bash
git switch -c feature/nazwa-zadania
```

Po zakończeniu pracy uruchom kontrole, zatwierdź zmiany i wypchnij branch:

```bash
pre-commit run --all-files
git add .
git commit -m "Describe changes"
git push -u origin feature/nazwa-zadania
```

Następnie utwórz Pull Request do brancha `main`.

### Uwagi

- Nie commituj środowiska `.venv/`, lokalnych sekretów ani surowych danych, jeśli repozytorium nie jest przeznaczone do ich przechowywania.
- Konfiguracje `pyproject.toml` i `.pre-commit-config.yaml` powinny być wersjonowane w Git.
- Jeśli zmienisz zależności projektu, zaktualizuj odpowiedni plik z zależnościami.
