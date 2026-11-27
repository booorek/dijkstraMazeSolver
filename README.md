## Jak odpalić
1. Utwórz i aktywuj środowisko wirtualne (albo użyj własnego `venv`):

```powershell
python -m venv env
env\Scripts\activate
```

2. Zainstaluj zależności

```powershell
pip install -r requirements.txt
```

3. Uruchom wizualizację labiryntu:

```powershell
python main.py
```

4. Uruchom pomiar złożoności:

```powershell
python benchmark.py
```