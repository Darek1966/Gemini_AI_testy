# 🌐 Gemini AI Testy

## 📌 O projekcie

Zaawansowana aplikacja demonstracyjna do testowania i prezentacji możliwości API Google Cloud AI. Projekt integruje najnowsze technologie sztucznej inteligencji Google w intuicyjnym interfejsie Streamlit, umożliwiając łatwe eksperymentowanie i porównywanie różnych usług AI.

### Zintegrowane usługi Google Cloud AI:

- **Gemini API** - multimodalne modele językowe najnowszej generacji
- **Vertex AI** - kompleksowa platforma uczenia maszynowego
- **Vision AI** - zaawansowane rozpoznawanie i analizowanie obrazów
- **Natural Language API** - analiza i przetwarzanie tekstu naturalnego
- **Text-to-Speech** - konwersja tekstu na realistycznie brzmiącą mowę

## 🚀 Rozpoczęcie pracy

### Wymagania wstępne

- Python 3.8+
- Konto Google Cloud Platform z aktywowanymi odpowiednimi API
- Plik uwierzytelniający `credentials.json`

### Instalacja i konfiguracja

1. Sklonuj repozytorium
   ```bash
   git clone https://github.com/Darek1966/Gemini_ai_testy.git
   cd Gemini_ai_testy
   ```

2. Zainstaluj wymagane pakiety
   ```bash
   pip install -r requirements.txt
   ```

3. Skonfiguruj uwierzytelnianie Google Cloud:
   - Utwórz projekt w [Google Cloud Console](https://console.cloud.google.com/)
   - Włącz wymagane API (Vertex AI, Vision AI, Natural Language API, Text-to-Speech)
   - Utwórz konto serwisowe i pobierz klucz `credentials.json`
   - Umieść plik `credentials.json` w głównym katalogu projektu

4. Uruchom aplikację
   ```bash
   streamlit run streamlit_app.py
   ```

## 🖥️ Wersja desktopowa

Projekt można skompilować do samodzielnej aplikacji desktopowej:

```bash
pyinstaller --name GoogleAIApp --onefile --noconsole main.py
```

Po kompilacji plik wykonywalny będzie dostępny w katalogu `dist/`.

## 🧪 Testowanie

Uruchom testy jednostkowe, aby zweryfikować poprawność funkcjonowania aplikacji:

```bash
pytest tests/
```

## 🛠️ Technologie

- [Streamlit](https://streamlit.io/) - framework do tworzenia interfejsów aplikacji danych
- [Google Cloud AI](https://cloud.google.com/products/ai) - pakiet usług AI
- [Google Generative AI](https://ai.google/discover/generativeai/) - biblioteka dla modeli Gemini
- [PyInstaller](https://www.pyinstaller.org/) - narzędzie do tworzenia aplikacji desktopowych

## 📜 Licencja

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Projekt jest udostępniany na licencji MIT. Szczegółowe informacje znajdują się w pliku [LICENSE](LICENSE).

## 👤 Autor

[![GitHub](https://img.shields.io/badge/GitHub-Darek1966-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Darek1966)

[![Email](https://img.shields.io/badge/Email-Kontakt-blue?style=for-the-badge&logo=gmail&logoColor=white)](mailto:netdark_1966@op.pl)

---

**Uwaga:** Projekt jest w fazie rozwoju. Zgłoszenia błędów i propozycje ulepszeń są mile widziane poprzez system Issues na GitHubie.
