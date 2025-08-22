## Krótkie instrukcje dla AI pracującego w repozytorium

Poniżej znajdziesz najważniejsze informacje, które pozwolą Ci szybko być produktywnym w tym projekcie.

1) Cel projektu
- Interaktywna aplikacja demonstracyjna integrująca usługi Google Cloud AI (Gemini/Vertex AI, Vision, Natural Language, Text-to-Speech) uruchamiana jako aplikacja Streamlit (`streamlit_app.py`).

2) Główne pliki i ich rola
- `streamlit_app.py` — główny interfejs użytkownika. Zawiera logikę wyboru usług, obsługę `st.session_state`, przykładowe zapytania i integracje z Vertex AI. Patrz: obsługa wyboru `choice`, przyciski ustawiające session_state i fragmenty inicjalizacji `vertexai.init` + `GenerativeModel`.
- `main.py` — prosty wrapper uruchamiający Streamlit z predefiniowanymi zmiennymi środowiskowymi (np. `STREAMLIT_SERVER_PORT=9999`) i wywołaniem `subprocess.run(["streamlit","run","streamlit_app.py", ...])`.
- `requirements.txt` — lista zależności (np. `streamlit`, `google-cloud-aiplatform`, `google-generativeai`, `pyinstaller`, `pytest`).
- `credentials.json` — oczekiwany plik klucza konta usługowego Google; `streamlit_app.py` szuka go w katalogu roboczym i ustawia `GOOGLE_APPLICATION_CREDENTIALS`.
- `README.md` — opis projektu, zawiera przydatne polecenia (uruchomienie Streamlit, PyInstaller).

3) „Big picture” architektury i przepływy
- Aplikacja to pojedynczy proces Streamlit: UI -> akcje użytkownika (przyciski/textarea) -> wywołania bibliotek Google Cloud. Nie ma mikroserwisów ani baz danych.
- Dane wejściowe od użytkownika trzymane są w `st.session_state` (prefiksy: `vertex_ai_*` dla Gemini). Po naciśnięciu "Generuj odpowiedź" kod inicjalizuje Vertex AI i wywołuje `model.generate_content(...)`, a wynik zapisuje do `st.session_state.vertex_ai_last_response`.

4) Krytyczne punkty integracji i wymagania środowiskowe
- Musi istnieć poprawny `credentials.json` w katalogu projektu. `streamlit_app.py` odczytuje pola z tego pliku (np. `project_id`) i ustawia `GOOGLE_APPLICATION_CREDENTIALS`.
- Zależności z `requirements.txt` muszą być zainstalowane; szczególnie `vertexai`/`google-generativeai` oraz `streamlit`.

5) Typowe polecenia developerskie (PowerShell)
```powershell
# Zainstaluj zależności
pip install -r requirements.txt

# Uruchom Streamlit bez wrappera
streamlit run streamlit_app.py

# Lub użyj wrappera, który ustawia env vars i uruchamia Streamlit
python .\main.py

# (opcjonalnie) Skompiluj jednoplikowo aplikację
pyinstaller --name GoogleAIApp --onefile --noconsole main.py
```

6) Wzorce i konwencje projektu
- UI logic: używaj `st.session_state` zamiast globalnych zmiennych do przechowywania stanu (klucze zaczynają się od `vertex_ai_` dla Gemini).
- Przyciski używają callbacków, które modyfikują `st.session_state` (np. `set_vertex_ai_sample_text`, `clear_vertex_ai_text`) — jeśli rozszerzasz UI, zachowaj ten styl.
- Model selection i konfiguracja regionu są realizowane jako `st.selectbox`/`st.radio` i bezpośrednio przekazywane do `vertexai.init`.
- Kopiowalny komponent HTML (funkcja `show_copyable_text`) generuje niestandardowy widget — modyfikuj ostrożnie (komponent korzysta z `components.html`).

7) Co agent AI może zmieniać bez pytań
- Poprawki kosmetyczne w UI w `streamlit_app.py` (etykiety, helpy, small refactors) i aktualizacje `requirements.txt` przy dodawaniu rzeczywistych zależności.

8) Co wymaga weryfikacji/zgody ludzkiej
- Zmiany w sposobie ładowania i przechowywania kluczy (`credentials.json`) — to kwestia bezpieczeństwa.
- Dodawanie realnych testów integracyjnych wymagających kont Google Cloud i prawdziwych credentiali.

9) Przykłady do naśladowania (odniesienia w kodzie)
- Ustawianie env var i uruchomienie Streamlit: `main.py` (linia z `os.environ[...]` i `subprocess.run(...)`).
- Inicjalizacja Vertex AI i generowanie treści: fragment w `streamlit_app.py` gdzie jest `vertexai.init(...)`, `GenerativeModel(model_name)` i `model.generate_content(...)`.

10) Dodatkowe uwagi praktyczne
- `README.md` sugeruje `pytest tests/` ale repo nie zawiera katalogu `tests/` — nie twórz testów integracyjnych zależnych od GCP bez zgody właściciela.
- Przy problemach z `st.set_page_config()` aplikacja ma instrukcję dla Windows (uruchomić PowerShell jako administrator). To odkrycie pozwala automatycznie doradzić użytkownikowi jak rozwiązać błąd konfiguracji strony.

Proszę o krótką informację zwrotną: czy chcesz, żebym dodał przykład unit-testu (mockując wywołania Vertex AI) lub dodał sprawdzanie istnienia `credentials.json` z czytelnym komunikatem przy starcie? 
