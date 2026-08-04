# sales 2024 — mini analiza

Eksport sprzedaży z 2024 (sztuczne dane, ale z typowymi brudami: różna wielkość liter, puste discounty, zwroty na minusie).

## setup

```bash
cd data-analytics-mini
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## co jest w środku

- `data/sales_2024.csv` — surowe dane
- `notebooks/analiza.ipynb` — tu siedzę i grzebię
- `scripts/quick_report.py` — jak chcesz szybko wykresy bez notebooka
- `output/` — tu lądują png / xlsx po odpaleniu skryptu

## jak odpalić

Notebook:
```bash
jupyter notebook notebooks/analiza.ipynb
```

Albo skrypt:
```bash
python scripts/quick_report.py
```

## na co patrzeć

1. które miasto / kategoria ciągnie przychód
2. online vs sklep vs marketplace
3. sezonowość (miesiące)
4. zwroty — ile tego jest i gdzie

Jak coś nie gra w danych, najpierw `clean` w notebooku, potem dopiero wykresy.
