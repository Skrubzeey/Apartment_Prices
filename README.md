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
Apartment_Prices/
│
├── apartment-price-prediction/        # Projekt Kedro
│   ├── conf/
│   │   ├── base/                      # Współdzielona konfiguracja Kedro
│   │   └── local/                     # Lokalna konfiguracja i sekrety
│   ├── data/
│   │   ├── 01_raw/                    # Dane wejściowe Kedro
│   │   ├── 02_intermediate/
│   │   ├── 03_primary/
│   │   ├── 04_feature/
│   │   ├── 05_model_input/
│   │   ├── 06_models/
│   │   ├── 07_model_output/
│   │   └── 08_reporting/
│   ├── notebooks/
│   ├── src/apartment_price_prediction/ # Kod pakietu i pipeline'y Kedro
│   ├── tests/
│   ├── pyproject.toml
│   └── requirements.txt
│
├── data/
│   ├── raw/                  # Lokalne pliki CSV, pomijane przez Git
│   └── processed/            # Lokalne dane przetworzone, pomijane przez Git
├── models/                   # Lokalne artefakty modeli
├── notebooks/                # Notatniki poza projektem Kedro
├── reports/                  # Lokalne raporty i wykresy
├── src/                      # Pozostałe moduły projektu
├── .env.example
├── .pre-commit-config.yaml
├── pyproject.toml            # Konfiguracja narzędzi repozytorium
├── requirements.txt          # Wspólne zależności projektu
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

Polecenia Kedro uruchamiaj z katalogu `apartment-price-prediction/`:

```bash
cd apartment-price-prediction
kedro info
```

Po dodaniu pipeline'ów można uruchomić przetwarzanie danych:

```bash
kedro run
```

Obecnie projekt zawiera szablon Kedro bez węzłów pipeline'u, dlatego `kedro run` nie wykona jeszcze przetwarzania.

Po zakończeniu pracy wróć do katalogu głównego repozytorium przed użyciem poleceń Git:

```bash
cd ..
```

## 📚 Referencje

- [Apartment Prices in Poland – Kaggle](https://www.kaggle.com/datasets/krzysztofjamroz/apartment-prices-in-poland)
- [Apartment for Sale in Poland – Data Analysis](https://www.kaggle.com/code/krzysztofjamroz/apartment-for-sale-in-poland-data-analysis)

## ⚙️ Konfiguracja środowiska

### Wymagania

- Python 3.10 lub nowszy.
- Git.
- pip.

### 1. Sklonuj repozytorium

```bash
git clone https://github.com/Skrubzeey/Apartment_Prices.git
cd Apartment_Prices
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

Zainstaluj wspólne zależności projektu z katalogu głównego:

```bash
python -m pip install -r requirements.txt
```

Następnie zainstaluj projekt Kedro wraz z zależnościami deweloperskimi:

```bash
cd apartment-price-prediction
python -m pip install -e ".[dev]"
cd ..
```

Zależności projektu Kedro są opisane w `apartment-price-prediction/pyproject.toml`. Opcja `[dev]` dołącza między innymi `pytest` i narzędzia potrzebne do kontroli kodu.

### 4. Skonfiguruj pre-commit

Zainstaluj lokalne hooki Git:

```bash
python -m pre_commit install
```

Uruchom wszystkie kontrole dla plików w repozytorium:

```bash
python -m pre_commit run --all-files
```

Hooki będą automatycznie uruchamiane przed kolejnymi commitami.

### 5. Sprawdź konfigurację Kedro

Przejdź do katalogu projektu Kedro i wyświetl informacje o projekcie:

```bash
cd apartment-price-prediction
kedro info
```

Jeśli pipeline'y zostały już zdefiniowane, możesz uruchomić przetwarzanie danych:

```bash
kedro run
```

Po zakończeniu pracy wróć do katalogu głównego repozytorium:

```bash
cd ..
```

### 6. Przygotuj dane

Pobierz zbiór [Apartment Prices in Poland – Kaggle](https://www.kaggle.com/datasets/krzysztofjamroz/apartment-prices-in-poland).

Umieść 11 plików `apartments_pl_YYYY_MM.csv` w katalogu danych wejściowych Kedro:

```text
apartment-price-prediction/data/01_raw/
```

Katalogi i ścieżki powinny być zgodne z konfiguracją w `apartment-price-prediction/conf/base/catalog.yml`. Pliki w `data/raw/` w katalogu głównym są lokalnymi danymi pomijanymi przez Git i nie są obecnie katalogiem wejściowym Kedro.

Jeżeli projekt wymaga danych uwierzytelniających, umieść je w lokalnym pliku `apartment-price-prediction/conf/local/credentials.yml`. Ten plik jest wykluczony z Git i nie powinien być commitowany.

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
- Plik `.env` utwórz na podstawie `.env.example`, jeśli projekt będzie korzystał ze zmiennych środowiskowych.
- Konfiguracje `pyproject.toml` i `.pre-commit-config.yaml` powinny być wersjonowane w Git.
- Jeśli zmienisz zależności projektu, zaktualizuj odpowiedni plik z zależnościami.
