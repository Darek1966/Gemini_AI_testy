import streamlit as st
import streamlit.components.v1 as components
import sys
import os

# Konfiguracja strony
try:
    st.set_page_config(page_title="Google AI Demo", layout="wide")
except Exception as e:
    st.error(f"Błąd konfiguracji strony: {str(e)}")
    st.info("Spróbuj uruchomić aplikację z podwyższonymi uprawnieniami lub na innym porcie (np. 9999)")
    if os.name == 'nt':  # Windows
        st.info("Na Windows uruchom wiersz poleceń lub PowerShell jako administrator i spróbuj ponownie.")


# Funkcja do wyświetlania tekstu do skopiowania
def show_copyable_text(text, title="Tekst do skopiowania"):
    """Wyświetla tekst w formacie łatwym do skopiowania"""
    import uuid

    # Generuj unikalny ID dla tego elementu
    element_id = f"copy_{uuid.uuid4().hex[:8]}"

    # Wyświetl tekst w komponencie, który można łatwo skopiować
    st.markdown(f"### 📋 {title}")

    # Stwórz HTML z textarea i przyciskiem
    html_code = f"""
    <div style="margin: 10px 0; border: 1px solid #ddd; border-radius: 8px; padding: 15px; background-color: #f8f9fa;">
        <textarea id="text_{element_id}" readonly 
                  style="width: 100%; height: 120px; padding: 10px; border: 1px solid #ccc; border-radius: 4px; 
                         font-family: 'Courier New', monospace; font-size: 14px; resize: vertical; 
                         background-color: white; color: #333;">{text}</textarea>
        <div style="margin-top: 10px; text-align: center;">
            <button id="btn_{element_id}" onclick="copyText_{element_id}()" 
                    style="background: #ff4b4b; color: white; border: none; padding: 10px 20px; 
                           border-radius: 6px; cursor: pointer; font-size: 14px; font-weight: bold;
                           transition: all 0.3s ease;">
                📋 Kliknij aby skopiować
            </button>
            <div id="status_{element_id}" style="margin-top: 8px; font-weight: bold; min-height: 20px;"></div>
        </div>
    </div>
    
    <script>
    function copyText_{element_id}() {{
        const textArea = document.getElementById('text_{element_id}');
        const statusDiv = document.getElementById('status_{element_id}');
        const button = document.getElementById('btn_{element_id}');
        
        // Wybierz cały tekst
        textArea.focus();
        textArea.select();
        textArea.setSelectionRange(0, textArea.value.length);
        
        let copySuccess = false;
        
        // Spróbuj nowoczesnego API
        if (navigator.clipboard && window.isSecureContext) {{
            navigator.clipboard.writeText(textArea.value).then(function() {{
                showSuccess();
            }}).catch(function(err) {{
                console.log('Clipboard API failed, trying fallback');
                tryFallback();
            }});
        }} else {{
            tryFallback();
        }}
        
        function tryFallback() {{
            try {{
                textArea.focus();
                textArea.select();
                const successful = document.execCommand('copy');
                if (successful) {{
                    showSuccess();
                }} else {{
                    showError();
                }}
            }} catch (err) {{
                showError();
            }}
        }}
        
        function showSuccess() {{
            statusDiv.innerHTML = '<span style="color: #28a745;">✅ Skopiowano do schowka!</span>';
            button.innerHTML = '✅ Skopiowano!';
            button.style.background = '#28a745';
            setTimeout(function() {{
                statusDiv.innerHTML = '<span style="color: #6c757d;">💡 Możesz teraz wkleić tekst używając Ctrl+V</span>';
                button.innerHTML = '📋 Kliknij aby skopiować';
                button.style.background = '#ff4b4b';
            }}, 3000);
        }}
        
        function showError() {{
            statusDiv.innerHTML = '<span style="color: #dc3545;">❌ Automatyczne kopiowanie nie działa.<br>Zaznacz tekst ręcznie i użyj Ctrl+C</span>';
            button.innerHTML = '❌ Błąd';
            button.style.background = '#dc3545';
            setTimeout(function() {{
                button.innerHTML = '📋 Kliknij aby skopiować';
                button.style.background = '#ff4b4b';
            }}, 3000);
        }}
    }}
    </script>
    """

    # Wyświetl HTML
    components.html(html_code, height=220)

    # Dodaj instrukcje
    st.info(
        "💡 **Instrukcje:** Kliknij przycisk powyżej aby skopiować tekst, lub zaznacz tekst ręcznie i użyj Ctrl+C (Windows/Linux) lub Cmd+C (Mac)"
    )


st.title("🌐 Google Cloud AI - Demo App")
st.sidebar.header("Wybierz usługę")

choice = st.sidebar.radio(
    "Usługi",
    [
        "Gemini (Vertex AI)",
        "Vision AI",
        "Natural Language API",
        "Text-to-Speech",
    ],
)

# VERTEX AI - Gemini
# if choice == "Gemini (Vertex AI)":
#    st.subheader("Testowanie modelu Gemini")
#    st.info("Tutaj możesz dodać kod integracji z Vertex AI.")

if choice == "Gemini (Vertex AI)":
    st.subheader("Testowanie modelu Gemini")

    # Importy potrzebne dla Gemini
    import os
    import json
    from google.oauth2 import service_account

    # Wybór metody dostępu do Gemini
    access_method = st.radio(
        "Wybierz metodę dostępu do Gemini:",
        ["Vertex AI (konto usługi)", "Google AI API (klucz API)"],
    )

    if access_method == "Vertex AI (konto usługi)":
        import vertexai
        from vertexai.generative_models import GenerativeModel

        try:
            # Ścieżka do pliku credentials.json
            credentials_path = os.path.join(os.getcwd(), "credentials.json")

            # Sprawdzenie, czy plik istnieje
            if not os.path.exists(credentials_path):
                st.error(
                    f"Plik credentials.json nie istnieje w ścieżce: {credentials_path}"
                )
            else:
                # Utworzenie obiektu credentials
                credentials = (
                    service_account.Credentials.from_service_account_file(
                        credentials_path
                    )
                )

                # Wczytanie danych z pliku credentials.json
                with open(credentials_path) as f:
                    cred_data = json.load(f)

                # Pobranie project_id
                project_id = cred_data.get("project_id")

                # Wybór regionu
                location = st.selectbox(
                    "Wybierz region:",
                    [
                        "global",
                        "europe-central2",
                        "europe-west3",
                        "europe-west1",
                        "europe-west4",
                        "europe-west2",
                        "us-central1",
                        "us-west1",
                        "us-east1",
                        "us-east4",
                    ],
                    index=1,  # europe-central2 - Warszawa, europe-west3 - Frankfurt, europe-west1 - Belgia, europe-west4 - Holandia.
                )

                # Wybór modelu
                model_name = st.selectbox(
                    "Wybierz model:",
                    [
                        "models/gemini-2.5-flash-lite",
                        "models/gemini-2.5-pro",
                        "models/gemini-2.5-flash",
                        "models/gemini-2.0-flash-001",
                        "models/gemini-2.0-flash-lite-001",
                        "models/gemini-embedding-001",
                        "models/text-embedding-005",
                        "models/text-multilingual-embedding-002",
                        "models/multimodalembedding@001",
                    ],
                    index=0,
                )

                # Ustawienie zmiennej środowiskowej dla tego procesu
                os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = credentials_path

                # Wyświetlenie informacji o konfiguracji
                st.info(
                    f"Używam projektu: {project_id} w regionie: {location}"
                )

                # Inicjalizacja session state dla Vertex AI
                if "vertex_ai_text_content" not in st.session_state:
                    st.session_state.vertex_ai_text_content = ""

                # Funkcje callback dla Vertex AI
                def clear_vertex_ai_text():
                    st.session_state.vertex_ai_text_content = ""
                    st.session_state.vertex_ai_input = ""
                    # Wyczyść również zapisane odpowiedzi
                    if hasattr(st.session_state, "vertex_ai_last_response"):
                        del st.session_state.vertex_ai_last_response
                    if hasattr(st.session_state, "vertex_ai_last_query"):
                        del st.session_state.vertex_ai_last_query
                    if hasattr(st.session_state, "show_vertex_copy_query"):
                        del st.session_state.show_vertex_copy_query
                    if hasattr(st.session_state, "show_vertex_copy_response"):
                        del st.session_state.show_vertex_copy_response

                def set_vertex_ai_sample_text(text):
                    st.session_state.vertex_ai_text_content = text
                    st.session_state.vertex_ai_input = text

                # Interfejs użytkownika
                user_input = st.text_area(
                    "Wprowadź zapytanie do modelu Gemini:",
                    height=150,
                    placeholder="Zadaj pytanie lub opisz zadanie dla modelu Gemini...",
                    key="vertex_ai_input",
                    value=st.session_state.vertex_ai_text_content,
                )

                # Aktualizuj session state
                if user_input != st.session_state.vertex_ai_text_content:
                    st.session_state.vertex_ai_text_content = user_input

                # Zarządzanie tekstem i statystyki
                if user_input.strip():
                    col1, col2, col3, col4 = st.columns([1, 1, 1, 1])
                    with col1:
                        if st.button(
                            "🗑️ Wyczyść zapytanie",
                            help="Usuń tekst zapytania",
                            on_click=clear_vertex_ai_text,
                        ):
                            pass
                    with col2:
                        word_count = len(user_input.split())
                        st.metric("Słowa", word_count)
                    with col3:
                        char_count = len(user_input)
                        st.metric("Znaki", char_count)
                    with col4:
                        if char_count > 1000:
                            st.metric(
                                "Status", "📝 Długie", delta="Szczegółowe"
                            )
                        elif char_count > 100:
                            st.metric("Status", "📄 Średnie", delta="Normalne")
                        else:
                            st.metric("Status", "💬 Krótkie", delta="Zwięzłe")
                else:
                    col1, col2 = st.columns([1, 3])
                    with col1:
                        st.button("🗑️ Wyczyść zapytanie", disabled=True)
                    with col2:
                        st.info("💡 Wprowadź zapytanie do modelu Gemini")

                # Przykładowe zapytania
                with st.expander("💡 Przykładowe zapytania do Gemini"):
                    st.markdown(
                        "**Kliknij, aby wstawić przykładowe zapytanie:**"
                    )

                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown("**🤖 Ogólne pytania:**")
                        st.button(
                            "Wyjaśnij AI",
                            help="Pytanie o sztuczną inteligencję",
                            on_click=set_vertex_ai_sample_text,
                            args=(
                                "Wyjaśnij mi w prosty sposób, czym jest sztuczna inteligencja i jak działa uczenie maszynowe.",
                            ),
                        )

                        st.button(
                            "Napisz kod Python",
                            help="Prośba o kod programistyczny",
                            on_click=set_vertex_ai_sample_text,
                            args=(
                                "Napisz funkcję w Pythonie, która sprawdza, czy podana liczba jest liczbą pierwszą. Dodaj komentarze wyjaśniające kod.",
                            ),
                        )

                        st.button(
                            "Analiza tekstu",
                            help="Zadanie analizy tekstu",
                            on_click=set_vertex_ai_sample_text,
                            args=(
                                "Przeanalizuj następujący tekst pod kątem sentymentu i głównych tematów: 'Dzisiejszy dzień był wyjątkowy. Udało mi się ukończyć ważny projekt i otrzymałem pozytywne opinie od zespołu.'",
                            ),
                        )

                    with col2:
                        st.markdown("**📚 Zadania kreatywne:**")
                        st.button(
                            "Napisz historię",
                            help="Zadanie kreatywne",
                            on_click=set_vertex_ai_sample_text,
                            args=(
                                "Napisz krótką historię science fiction o robotach, które odkrywają emocje. Historia powinna mieć około 200 słów.",
                            ),
                        )

                        st.button(
                            "Tłumaczenie",
                            help="Zadanie tłumaczenia",
                            on_click=set_vertex_ai_sample_text,
                            args=(
                                "Przetłumacz następujący tekst na język angielski i wyjaśnij trudniejsze wyrażenia: 'Technologia blockchain rewolucjonizuje sposób, w jaki przechowujemy i weryfikujemy dane.'",
                            ),
                        )

                        st.button(
                            "Podsumowanie",
                            help="Zadanie podsumowania",
                            on_click=set_vertex_ai_sample_text,
                            args=(
                                "Podsumuj w 3 punktach główne zalety i wady pracy zdalnej z perspektywy pracownika i pracodawcy.",
                            ),
                        )

                temperature = st.slider(
                    "Temperatura (kreatywność)",
                    min_value=0.0,
                    max_value=1.0,
                    value=0.2,
                    step=0.1,
                )

                if st.button("Generuj odpowiedź"):
                    if user_input:
                        with st.spinner("Generowanie odpowiedzi..."):
                            try:
                                # Inicjalizacja Vertex AI z jawnym podaniem credentials
                                vertexai.init(
                                    project=project_id,
                                    location=location,
                                    credentials=credentials,
                                )

                                # Inicjalizacja modelu Gemini
                                model = GenerativeModel(model_name)

                                # Generowanie odpowiedzi
                                response = model.generate_content(
                                    user_input,
                                    generation_config={
                                        "temperature": temperature
                                    },
                                )

                                # Zapisz odpowiedź w session state
                                st.session_state.vertex_ai_last_response = (
                                    response.text
                                )
                                st.session_state.vertex_ai_last_query = (
                                    user_input
                                )

                                # Wyświetlenie odpowiedzi
                                st.markdown("### 🤖 Odpowiedź Gemini:")
                                st.write(response.text)

                                # Opcje po wygenerowaniu odpowiedzi
                                st.markdown("---")
                                col1, col2, col3 = st.columns(3)

                                with col1:
                                    if st.button(
                                        "📋 Kopiuj zapytanie",
                                        help="Skopiuj zapytanie do schowka",
                                    ):
                                        st.session_state.show_vertex_copy_query = (
                                            True
                                        )

                                with col2:
                                    if st.button(
                                        "📄 Kopiuj odpowiedź",
                                        help="Skopiuj odpowiedź do schowka",
                                    ):
                                        st.session_state.show_vertex_copy_response = (
                                            True
                                        )

                                with col3:
                                    if st.button(
                                        "🔄 Nowa konwersacja",
                                        help="Wyczyść zapytanie i rozpocznij nową konwersację",
                                        on_click=clear_vertex_ai_text,
                                    ):
                                        pass

                            except Exception as model_error:
                                st.error(
                                    f"Błąd podczas generowania odpowiedzi: {str(model_error)}"
                                )
                                st.info(
                                    """
                                Możliwe przyczyny błędu:
                                1. Model może nie być dostępny w wybranym regionie
                                2. Niepoprawna nazwa modelu
                                3. API Vertex AI lub Generative AI nie jest włączone
                                4. Konto usługi nie ma odpowiednich uprawnień
                                
                                Spróbuj:
                                - Zmienić region (np. us-west1, europe-west4)
                                - Zmienić nazwę modelu
                                - Włączyć API w konsoli Google Cloud
                                - Nadać odpowiednie uprawnienia kontu usługi
                                """
                                )
                    else:
                        st.warning("Wprowadź tekst zapytania.")

        except Exception as e:
            st.error(f"Wystąpił błąd: {str(e)}")
            st.info(
                """
            Aby rozwiązać problem z dostępem do modelu Gemini:
            
            1. Upewnij się, że API Vertex AI i Generative AI są włączone w konsoli Google Cloud
            2. Sprawdź, czy konto usługi ma role "Vertex AI User" i "Vertex AI Service Agent"
            3. Spróbuj inny region (us-west1, europe-west4, asia-southeast1)
            4. Upewnij się, że używasz najnowszej wersji biblioteki: pip install --upgrade google-cloud-aiplatform
            """
            )

    # Wyświetl tekst do kopiowania dla Vertex AI (poza blokiem try-except)
    if (
        hasattr(st.session_state, "show_vertex_copy_query")
        and st.session_state.show_vertex_copy_query
    ):
        if hasattr(st.session_state, "vertex_ai_last_query"):
            show_copyable_text(
                st.session_state.vertex_ai_last_query,
                "Zapytanie do skopiowania",
            )
            st.session_state.show_vertex_copy_query = False

    if (
        hasattr(st.session_state, "show_vertex_copy_response")
        and st.session_state.show_vertex_copy_response
    ):
        if hasattr(st.session_state, "vertex_ai_last_response"):
            show_copyable_text(
                st.session_state.vertex_ai_last_response,
                "Odpowiedź do skopiowania",
            )
            st.session_state.show_vertex_copy_response = False

    elif access_method == "Google AI API (klucz API)":
        try:
            # Sprawdź czy biblioteka jest zainstalowana
            try:
                import google.generativeai as genai
            except ImportError:
                st.error(
                    "Biblioteka Google Generative AI nie jest zainstalowana."
                )
                st.info(
                    "Zainstaluj bibliotekę używając: pip install google-generativeai"
                )
                st.stop()

            # Interfejs użytkownika dla klucza API
            api_key = st.text_input(
                "Wprowadź klucz API Google AI (wymagany dla Gemini):",
                type="password",
            )

            if api_key:
                # Konfiguracja Google AI
                genai.configure(api_key=api_key)

                # Wybór modelu
                model_name = st.selectbox(
                    "Wybierz model:",
                    [
                        "gemini-2.5-pro",
                        "gemini-2.5-flash",
                        "gemini-2.5-flash-lite",
                        "gemini-2.0-flash-001",
                        "gemini-2.0-flash-lite-001",
                        "gemini-embedding-001",
                        "text-embedding-005",
                        "text-multilingual-embedding-002",
                        "multimodalembedding@001",
                    ],
                    index=0,
                )

                # Inicjalizacja session state dla Google AI API
                if "google_ai_text_content" not in st.session_state:
                    st.session_state.google_ai_text_content = ""

                # Funkcje callback dla Google AI API
                def clear_google_ai_text():
                    st.session_state.google_ai_text_content = ""
                    st.session_state.google_ai_input = ""
                    # Wyczyść również zapisane odpowiedzi
                    if hasattr(st.session_state, "google_ai_last_response"):
                        del st.session_state.google_ai_last_response
                    if hasattr(st.session_state, "google_ai_last_query"):
                        del st.session_state.google_ai_last_query
                    if hasattr(st.session_state, "show_google_copy_query"):
                        del st.session_state.show_google_copy_query
                    if hasattr(st.session_state, "show_google_copy_response"):
                        del st.session_state.show_google_copy_response

                def set_google_ai_sample_text(text):
                    st.session_state.google_ai_text_content = text
                    st.session_state.google_ai_input = text

                # Interfejs użytkownika
                user_input = st.text_area(
                    "Wprowadź zapytanie do modelu Gemini:",
                    height=150,
                    placeholder="Zadaj pytanie lub opisz zadanie dla modelu Gemini...",
                    key="google_ai_input",
                    value=st.session_state.google_ai_text_content,
                )

                # Aktualizuj session state
                if user_input != st.session_state.google_ai_text_content:
                    st.session_state.google_ai_text_content = user_input

                # Zarządzanie tekstem i statystyki
                if user_input.strip():
                    col1, col2, col3, col4 = st.columns([1, 1, 1, 1])
                    with col1:
                        if st.button(
                            "🗑️ Wyczyść zapytanie",
                            help="Usuń tekst zapytania",
                            on_click=clear_google_ai_text,
                            key="clear_google_ai",
                        ):
                            pass
                    with col2:
                        word_count = len(user_input.split())
                        st.metric("Słowa", word_count)
                    with col3:
                        char_count = len(user_input)
                        st.metric("Znaki", char_count)
                    with col4:
                        if char_count > 1000:
                            st.metric(
                                "Status", "📝 Długie", delta="Szczegółowe"
                            )
                        elif char_count > 100:
                            st.metric("Status", "📄 Średnie", delta="Normalne")
                        else:
                            st.metric("Status", "💬 Krótkie", delta="Zwięzłe")
                else:
                    col1, col2 = st.columns([1, 3])
                    with col1:
                        st.button(
                            "🗑️ Wyczyść zapytanie",
                            disabled=True,
                            key="clear_google_ai_disabled",
                        )
                    with col2:
                        st.info("💡 Wprowadź zapytanie do modelu Gemini")

                # Przykładowe zapytania
                with st.expander("💡 Przykładowe zapytania do Gemini"):
                    st.markdown(
                        "**Kliknij, aby wstawić przykładowe zapytanie:**"
                    )

                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown("**🤖 Ogólne pytania:**")
                        st.button(
                            "Wyjaśnij AI",
                            help="Pytanie o sztuczną inteligencję",
                            on_click=set_google_ai_sample_text,
                            args=(
                                "Wyjaśnij mi w prosty sposób, czym jest sztuczna inteligencja i jak działa uczenie maszynowe.",
                            ),
                            key="google_ai_sample_1",
                        )

                        st.button(
                            "Napisz kod Python",
                            help="Prośba o kod programistyczny",
                            on_click=set_google_ai_sample_text,
                            args=(
                                "Napisz funkcję w Pythonie, która sprawdza, czy podana liczba jest liczbą pierwszą. Dodaj komentarze wyjaśniające kod.",
                            ),
                            key="google_ai_sample_2",
                        )

                        st.button(
                            "Analiza tekstu",
                            help="Zadanie analizy tekstu",
                            on_click=set_google_ai_sample_text,
                            args=(
                                "Przeanalizuj następujący tekst pod kątem sentymentu i głównych tematów: 'Dzisiejszy dzień był wyjątkowy. Udało mi się ukończyć ważny projekt i otrzymałem pozytywne opinie od zespołu.'",
                            ),
                            key="google_ai_sample_3",
                        )

                    with col2:
                        st.markdown("**📚 Zadania kreatywne:**")
                        st.button(
                            "Napisz historię",
                            help="Zadanie kreatywne",
                            on_click=set_google_ai_sample_text,
                            args=(
                                "Napisz krótką historię science fiction o robotach, które odkrywają emocje. Historia powinna mieć około 200 słów.",
                            ),
                            key="google_ai_sample_4",
                        )

                        st.button(
                            "Tłumaczenie",
                            help="Zadanie tłumaczenia",
                            on_click=set_google_ai_sample_text,
                            args=(
                                "Przetłumacz następujący tekst na język angielski i wyjaśnij trudniejsze wyrażenia: 'Technologia blockchain rewolucjonizuje sposób, w jaki przechowujemy i weryfikujemy dane.'",
                            ),
                            key="google_ai_sample_5",
                        )

                        st.button(
                            "Podsumowanie",
                            help="Zadanie podsumowania",
                            on_click=set_google_ai_sample_text,
                            args=(
                                "Podsumuj w 3 punktach główne zalety i wady pracy zdalnej z perspektywy pracownika i pracodawcy.",
                            ),
                            key="google_ai_sample_6",
                        )

                temperature = st.slider(
                    "Temperatura (kreatywność)",
                    min_value=0.0,
                    max_value=1.0,
                    value=0.2,
                    step=0.1,
                )

                if st.button("Generuj odpowiedź"):
                    if user_input:
                        with st.spinner("Generowanie odpowiedzi..."):
                            try:
                                # Inicjalizacja modelu Gemini
                                model = genai.GenerativeModel(model_name)

                                # Generowanie odpowiedzi
                                response = model.generate_content(
                                    user_input,
                                    generation_config={
                                        "temperature": temperature
                                    },
                                )

                                # Zapisz odpowiedź w session state
                                st.session_state.google_ai_last_response = (
                                    response.text
                                )
                                st.session_state.google_ai_last_query = (
                                    user_input
                                )

                                # Wyświetlenie odpowiedzi
                                st.markdown("### 🤖 Odpowiedź Gemini:")
                                st.write(response.text)

                                # Opcje po wygenerowaniu odpowiedzi
                                st.markdown("---")
                                col1, col2, col3 = st.columns(3)

                                with col1:
                                    if st.button(
                                        "📋 Kopiuj zapytanie",
                                        help="Skopiuj zapytanie do schowka",
                                        key="copy_query_google_ai",
                                    ):
                                        st.session_state.show_google_copy_query = (
                                            True
                                        )

                                with col2:
                                    if st.button(
                                        "📄 Kopiuj odpowiedź",
                                        help="Skopiuj odpowiedź do schowka",
                                        key="copy_response_google_ai",
                                    ):
                                        st.session_state.show_google_copy_response = (
                                            True
                                        )

                                with col3:
                                    if st.button(
                                        "🔄 Nowa konwersacja",
                                        help="Wyczyść zapytanie i rozpocznij nową konwersację",
                                        on_click=clear_google_ai_text,
                                        key="new_conversation_google_ai",
                                    ):
                                        pass

                            except Exception as model_error:
                                st.error(
                                    f"Błąd podczas generowania odpowiedzi: {str(model_error)}"
                                )
                                st.info(
                                    """
                                Możliwe przyczyny błędu:
                                1. Nieprawidłowy klucz API
                                2. Brak dostępu do wybranego modelu
                                3. Przekroczony limit zapytań
                                
                                Sprawdź swój klucz API i upewnij się, że masz dostęp do modeli Gemini.
                                """
                                )
                    else:
                        st.warning("Wprowadź tekst zapytania.")
            else:
                st.info(
                    """
                Aby korzystać z Google AI API:
                
                1. Utwórz klucz API w konsoli Google Cloud:
                   - Przejdź do "APIs & Services" > "Credentials"
                   - Kliknij "Create Credentials" > "API Key"
                2. Włącz API Generative Language w konsoli Google Cloud
                3. Wprowadź klucz API w polu powyżej
                """
                )

        except Exception as e:
            st.error(f"Wystąpił błąd: {str(e)}")
            st.info(
                """
            Aby korzystać z Google AI SDK:
            
            1. Zainstaluj bibliotekę: pip install google-generativeai
            2. Utwórz klucz API w konsoli Google Cloud
            3. Włącz API Generative Language w konsoli Google Cloud
            """
            )

    # Wyświetl tekst do kopiowania dla Google AI API (poza blokiem try-except)
    if (
        hasattr(st.session_state, "show_google_copy_query")
        and st.session_state.show_google_copy_query
    ):
        if hasattr(st.session_state, "google_ai_last_query"):
            show_copyable_text(
                st.session_state.google_ai_last_query,
                "Zapytanie do skopiowania",
            )
            st.session_state.show_google_copy_query = False

    if (
        hasattr(st.session_state, "show_google_copy_response")
        and st.session_state.show_google_copy_response
    ):
        if hasattr(st.session_state, "google_ai_last_response"):
            show_copyable_text(
                st.session_state.google_ai_last_response,
                "Odpowiedź do skopiowania",
            )
            st.session_state.show_google_copy_response = False

###

# VISION AI - Cloud Vision API
# elif choice == "Vision AI":
#    st.subheader("Analiza obrazu w Vision AI")
#   st.info("Tutaj możesz dodać kod integracji z Cloud Vision API.")
elif choice == "Vision AI":
    st.subheader("Analiza obrazu w Vision AI")

    # Importy dla Vision AI
    from google.cloud import vision
    from google.oauth2 import service_account
    import os

    # Funkcja do tłumaczenia likelihood na język polski
    def translate_likelihood(likelihood):
        likelihood_map = {
            "UNKNOWN": "Nieznane",
            "VERY_UNLIKELY": "Bardzo mało prawdopodobne",
            "UNLIKELY": "Mało prawdopodobne",
            "POSSIBLE": "Możliwe",
            "LIKELY": "Prawdopodobne",
            "VERY_LIKELY": "Bardzo prawdopodobne",
        }
        return likelihood_map.get(likelihood, likelihood)

    # Funkcja do tłumaczenia nazw obiektów na język polski
    def translate_object_name(name):
        object_translations = {
            "Person": "Osoba",
            "Car": "Samochód",
            "Vehicle": "Pojazd",
            "Building": "Budynek",
            "Tree": "Drzewo",
            "Plant": "Roślina",
            "Animal": "Zwierzę",
            "Dog": "Pies",
            "Cat": "Kot",
            "Bird": "Ptak",
            "Food": "Jedzenie",
            "Furniture": "Meble",
            "Chair": "Krzesło",
            "Table": "Stół",
            "Book": "Książka",
            "Computer": "Komputer",
            "Phone": "Telefon",
            "Clothing": "Ubranie",
            "Footwear": "Obuwie",
            "Bag": "Torba",
            "Bottle": "Butelka",
            "Cup": "Kubek",
            "Glass": "Szklanka",
            "Plate": "Talerz",
            "Bowl": "Miska",
            "Spoon": "Łyżka",
            "Fork": "Widelec",
            "Knife": "Nóż",
            "Window": "Okno",
            "Door": "Drzwi",
            "Wall": "Ściana",
            "Floor": "Podłoga",
            "Ceiling": "Sufit",
            "Light": "Światło",
            "Lamp": "Lampa",
            "Clock": "Zegar",
            "Picture": "Obraz",
            "Mirror": "Lustro",
            "Flower": "Kwiat",
            "Sky": "Niebo",
            "Cloud": "Chmura",
            "Water": "Woda",
            "Mountain": "Góra",
            "Road": "Droga",
            "Street": "Ulica",
            "Sign": "Znak",
            "Traffic light": "Sygnalizacja świetlna",
            "Bicycle": "Rower",
            "Motorcycle": "Motocykl",
            "Bus": "Autobus",
            "Truck": "Ciężarówka",
            "Train": "Pociąg",
            "Airplane": "Samolot",
            "Boat": "Łódź",
            "Ship": "Statek",
        }
        return object_translations.get(name, name)

    # Funkcja do rozpoznawania nazw kolorów na podstawie RGB
    def get_color_name(r, g, b):
        # Podstawowe kolory z nazwami polskimi
        colors = {
            "Czarny": (0, 0, 0),
            "Biały": (255, 255, 255),
            "Czerwony": (255, 0, 0),
            "Zielony": (0, 255, 0),
            "Niebieski": (0, 0, 255),
            "Żółty": (255, 255, 0),
            "Magenta": (255, 0, 255),
            "Cyjan": (0, 255, 255),
            "Szary": (128, 128, 128),
            "Ciemnoszary": (64, 64, 64),
            "Jasnoszary": (192, 192, 192),
            "Brązowy": (165, 42, 42),
            "Pomarańczowy": (255, 165, 0),
            "Różowy": (255, 192, 203),
            "Fioletowy": (128, 0, 128),
            "Granatowy": (0, 0, 128),
            "Oliwkowy": (128, 128, 0),
            "Limonkowy": (0, 255, 0),
            "Akwamaryna": (127, 255, 212),
            "Beżowy": (245, 245, 220),
        }

        # Znajdź najbliższy kolor
        min_distance = float("inf")
        closest_color = "Nieznany"

        for color_name, (cr, cg, cb) in colors.items():
            # Oblicz odległość euklidesową w przestrzeni RGB
            distance = ((r - cr) ** 2 + (g - cg) ** 2 + (b - cb) ** 2) ** 0.5
            if distance < min_distance:
                min_distance = distance
                closest_color = color_name

        # Jeśli odległość jest bardzo duża, zwróć opis na podstawie składowych
        if min_distance > 100:
            if r > 200 and g > 200 and b > 200:
                return "Jasny"
            elif r < 50 and g < 50 and b < 50:
                return "Ciemny"
            elif r > g and r > b:
                return "Czerwonawy"
            elif g > r and g > b:
                return "Zielonawy"
            elif b > r and b > g:
                return "Niebieski"
            else:
                return "Mieszany"

        return closest_color

    try:
        # Ścieżka do pliku credentials.json
        credentials_path = os.path.join(os.getcwd(), "credentials.json")

        # Utworzenie obiektu credentials
        credentials = service_account.Credentials.from_service_account_file(
            credentials_path
        )

        # Interfejs użytkownika
        uploaded_file = st.file_uploader(
            "Wybierz obraz do analizy", type=["jpg", "jpeg", "png"]
        )

        if uploaded_file is not None:
            # Wyświetl przesłany obraz
            st.image(
                uploaded_file,
                caption="Przesłany obraz",
                use_container_width=True,
            )

            # Opcje analizy z unikalnym kluczem
            analysis_options = st.multiselect(
                "Wybierz typy analizy:",
                [
                    "Detekcja twarzy",
                    "Detekcja tekstu (OCR)",
                    "Detekcja obiektów",
                    "Analiza kolorów",
                    "Detekcja znaków",
                ],
                key="vision_analysis_options",  # Dodany unikalny klucz
            )

            # Jeden przycisk do analizy
            analyze_button = st.button("Analizuj obraz", key="analyze_image")
            if analyze_button:
                if not analysis_options:
                    st.warning("Wybierz co najmniej jeden typ analizy.")
                else:
                    with st.spinner("Analizowanie obrazu..."):
                        try:
                            # Inicjalizacja klienta Vision z jawnym podaniem credentials
                            client = vision.ImageAnnotatorClient(
                                credentials=credentials
                            )

                            # Przygotowanie obrazu
                            content = uploaded_file.getvalue()
                            image = vision.Image(content=content)

                            # Wykonanie wybranych analiz
                            results = {}

                            # Detekcja twarzy
                            if "Detekcja twarzy" in analysis_options:
                                faces = client.face_detection(
                                    image=image
                                ).face_annotations
                                results["faces"] = faces

                            # Detekcja tekstu (OCR)
                            if "Detekcja tekstu (OCR)" in analysis_options:
                                texts = client.text_detection(
                                    image=image
                                ).text_annotations
                                results["texts"] = texts

                            # Detekcja obiektów
                            if "Detekcja obiektów" in analysis_options:
                                objects = client.object_localization(
                                    image=image
                                ).localized_object_annotations
                                results["objects"] = objects

                            # Analiza kolorów
                            if "Analiza kolorów" in analysis_options:
                                colors = client.image_properties(
                                    image=image
                                ).image_properties_annotation
                                results["colors"] = colors

                            # Detekcja znaków (landmarks)
                            if "Detekcja znaków" in analysis_options:
                                landmarks = client.landmark_detection(
                                    image=image
                                ).landmark_annotations
                                results["landmarks"] = landmarks

                            # Wyświetlenie wyników
                            st.subheader("Wyniki analizy:")

                            # Wyniki detekcji twarzy
                            if "faces" in results and results["faces"]:
                                st.markdown("### 👤 Detekcja twarzy")
                                face_count = len(results["faces"])
                                if face_count == 1:
                                    st.success(
                                        f"Znaleziono {face_count} twarz"
                                    )
                                elif face_count < 5:
                                    st.success(
                                        f"Znaleziono {face_count} twarze"
                                    )
                                else:
                                    st.success(
                                        f"Znaleziono {face_count} twarzy"
                                    )

                                for i, face in enumerate(results["faces"]):
                                    with st.expander(f"Twarz {i+1}"):
                                        st.write(
                                            f"**Prawdopodobieństwo wykrycia:** {face.detection_confidence:.2%}"
                                        )
                                        st.write(
                                            f"**Radość:** {translate_likelihood(face.joy_likelihood.name)}"
                                        )
                                        st.write(
                                            f"**Smutek:** {translate_likelihood(face.sorrow_likelihood.name)}"
                                        )
                                        st.write(
                                            f"**Złość:** {translate_likelihood(face.anger_likelihood.name)}"
                                        )
                                        st.write(
                                            f"**Zaskoczenie:** {translate_likelihood(face.surprise_likelihood.name)}"
                                        )
                                        st.write(
                                            f"**Nakrycie głowy:** {translate_likelihood(face.headwear_likelihood.name)}"
                                        )
                                        st.write(
                                            f"**Rozmycie:** {translate_likelihood(face.blurred_likelihood.name)}"
                                        )

                                        # Dodatkowe informacje o twarzy
                                        if hasattr(
                                            face, "under_exposed_likelihood"
                                        ):
                                            st.write(
                                                f"**Niedoświetlenie:** {translate_likelihood(face.under_exposed_likelihood.name)}"
                                            )
                                        if hasattr(face, "pan_angle"):
                                            st.write(
                                                f"**Kąt obrotu (pan):** {face.pan_angle:.1f}°"
                                            )
                                        if hasattr(face, "tilt_angle"):
                                            st.write(
                                                f"**Kąt nachylenia (tilt):** {face.tilt_angle:.1f}°"
                                            )
                                        if hasattr(face, "roll_angle"):
                                            st.write(
                                                f"**Kąt obrotu (roll):** {face.roll_angle:.1f}°"
                                            )
                            elif "faces" in results:
                                st.markdown("### 👤 Detekcja twarzy")
                                st.info("Nie znaleziono twarzy na obrazie")

                            # Wyniki detekcji tekstu
                            if "texts" in results and results["texts"]:
                                st.markdown("### 📝 Detekcja tekstu (OCR)")
                                st.success("Znaleziono tekst na obrazie")

                                # Pierwszy element zawiera cały tekst
                                full_text = results["texts"][0].description
                                st.text_area(
                                    "Wykryty tekst:",
                                    value=full_text,
                                    height=100,
                                    key="detected_text_area",
                                )

                                # Statystyki tekstu
                                word_count = len(full_text.split())
                                char_count = len(full_text)
                                line_count = len(full_text.split("\n"))

                                col1, col2, col3 = st.columns(3)
                                with col1:
                                    st.metric("Liczba słów", word_count)
                                with col2:
                                    st.metric("Liczba znaków", char_count)
                                with col3:
                                    st.metric("Liczba linii", line_count)

                                # Szczegóły poszczególnych słów
                                if len(results["texts"]) > 1:
                                    with st.expander(
                                        f"Szczegóły poszczególnych elementów ({len(results['texts'])-1} elementów)"
                                    ):
                                        for i, text in enumerate(
                                            results["texts"][1:], 1
                                        ):
                                            st.write(
                                                f"**Element {i}:** `{text.description}`"
                                            )

                                            # Informacje o pozycji
                                            if (
                                                hasattr(text, "bounding_poly")
                                                and text.bounding_poly
                                            ):
                                                vertices = (
                                                    text.bounding_poly.vertices
                                                )
                                                if vertices:
                                                    st.write(
                                                        f"**Pozycja:** x={vertices[0].x}, y={vertices[0].y}"
                                                    )

                                            # Pewność (jeśli dostępna)
                                            if hasattr(text, "confidence"):
                                                st.write(
                                                    f"**Pewność:** {text.confidence:.2%}"
                                                )
                                            else:
                                                st.write(
                                                    "**Pewność:** Brak danych"
                                                )

                                            st.write("---")
                            elif "texts" in results:
                                st.markdown("### 📝 Detekcja tekstu (OCR)")
                                st.info("Nie znaleziono tekstu na obrazie")

                            # Wyniki detekcji obiektów
                            if "objects" in results and results["objects"]:
                                st.markdown("### 🎯 Detekcja obiektów")
                                object_count = len(results["objects"])
                                if object_count == 1:
                                    st.success(
                                        f"Znaleziono {object_count} obiekt"
                                    )
                                elif object_count < 5:
                                    st.success(
                                        f"Znaleziono {object_count} obiekty"
                                    )
                                else:
                                    st.success(
                                        f"Znaleziono {object_count} obiektów"
                                    )

                                for i, obj in enumerate(results["objects"]):
                                    polish_name = translate_object_name(
                                        obj.name
                                    )
                                    with st.expander(
                                        f"Obiekt {i+1}: {polish_name}"
                                    ):
                                        st.write(
                                            f"**Nazwa (PL):** {polish_name}"
                                        )
                                        st.write(f"**Nazwa (EN):** {obj.name}")
                                        st.write(
                                            f"**Pewność:** {obj.score:.2%}"
                                        )

                                        # Szczegółowe informacje o pozycji
                                        if (
                                            obj.bounding_poly
                                            and obj.bounding_poly.normalized_vertices
                                        ):
                                            vertices = (
                                                obj.bounding_poly.normalized_vertices
                                            )
                                            st.write(
                                                f"**Pozycja (lewy górny róg):** x={vertices[0].x:.3f}, y={vertices[0].y:.3f}"
                                            )

                                            # Oblicz wymiary obiektu
                                            if len(vertices) >= 4:
                                                width = abs(
                                                    vertices[2].x
                                                    - vertices[0].x
                                                )
                                                height = abs(
                                                    vertices[2].y
                                                    - vertices[0].y
                                                )
                                                st.write(
                                                    f"**Wymiary:** szerokość={width:.3f}, wysokość={height:.3f}"
                                                )
                                                st.write(
                                                    f"**Powierzchnia:** {width * height:.3f} (względem całego obrazu)"
                                                )
                            elif "objects" in results:
                                st.markdown("### 🎯 Detekcja obiektów")
                                st.info("Nie znaleziono obiektów na obrazie")

                            # Wyniki analizy kolorów
                            if "colors" in results and results["colors"]:
                                st.markdown("### 🎨 Analiza kolorów")
                                dominant_colors = results[
                                    "colors"
                                ].dominant_colors.colors

                                if dominant_colors:
                                    color_count = len(dominant_colors)
                                    if color_count == 1:
                                        st.success(
                                            f"Znaleziono {color_count} dominujący kolor"
                                        )
                                    elif color_count < 5:
                                        st.success(
                                            f"Znaleziono {color_count} dominujące kolory"
                                        )
                                    else:
                                        st.success(
                                            f"Znaleziono {color_count} dominujących kolorów"
                                        )

                                    # Wyświetl do 5 najważniejszych kolorów
                                    display_count = min(
                                        len(dominant_colors), 5
                                    )
                                    cols = st.columns(display_count)

                                    for i, color in enumerate(
                                        dominant_colors[:display_count]
                                    ):
                                        with cols[i]:
                                            rgb = color.color
                                            hex_color = f"#{int(rgb.red):02x}{int(rgb.green):02x}{int(rgb.blue):02x}"

                                            # Nazwa koloru na podstawie RGB
                                            color_name = get_color_name(
                                                int(rgb.red),
                                                int(rgb.green),
                                                int(rgb.blue),
                                            )

                                            st.color_picker(
                                                f"Kolor {i+1}",
                                                value=hex_color,
                                                disabled=True,
                                                key=f"color_picker_{i}",
                                            )
                                            st.write(
                                                f"**Nazwa:** {color_name}"
                                            )
                                            st.write(
                                                f"**RGB:** ({int(rgb.red)}, {int(rgb.green)}, {int(rgb.blue)})"
                                            )
                                            st.write(
                                                f"**HEX:** {hex_color.upper()}"
                                            )
                                            st.write(
                                                f"**Udział w obrazie:** {color.score:.1%}"
                                            )
                                            st.write(
                                                f"**Pokrycie pikseli:** {color.pixel_fraction:.1%}"
                                            )

                                    # Szczegółowa tabela wszystkich kolorów
                                    if len(dominant_colors) > 5:
                                        with st.expander(
                                            f"Wszystkie kolory ({len(dominant_colors)} kolorów)"
                                        ):
                                            color_data = []
                                            for i, color in enumerate(
                                                dominant_colors
                                            ):
                                                rgb = color.color
                                                hex_color = f"#{int(rgb.red):02x}{int(rgb.green):02x}{int(rgb.blue):02x}"
                                                color_name = get_color_name(
                                                    int(rgb.red),
                                                    int(rgb.green),
                                                    int(rgb.blue),
                                                )

                                                color_data.append(
                                                    {
                                                        "Nr": i + 1,
                                                        "Nazwa": color_name,
                                                        "RGB": f"({int(rgb.red)}, {int(rgb.green)}, {int(rgb.blue)})",
                                                        "HEX": hex_color.upper(),
                                                        "Udział": f"{color.score:.1%}",
                                                        "Piksele": f"{color.pixel_fraction:.1%}",
                                                    }
                                                )

                                            import pandas as pd

                                            df_colors = pd.DataFrame(
                                                color_data
                                            )
                                            st.dataframe(
                                                df_colors,
                                                use_container_width=True,
                                            )
                                else:
                                    st.info(
                                        "Nie udało się przeanalizować kolorów"
                                    )
                            elif "colors" in results:
                                st.markdown("### 🎨 Analiza kolorów")
                                st.info("Nie udało się przeanalizować kolorów")

                            # Wyniki detekcji znaków/miejsc
                            if "landmarks" in results and results["landmarks"]:
                                st.markdown("### 🏛️ Detekcja znaków/miejsc")
                                landmark_count = len(results["landmarks"])
                                if landmark_count == 1:
                                    st.success(
                                        f"Znaleziono {landmark_count} znane miejsce"
                                    )
                                elif landmark_count < 5:
                                    st.success(
                                        f"Znaleziono {landmark_count} znane miejsca"
                                    )
                                else:
                                    st.success(
                                        f"Znaleziono {landmark_count} znanych miejsc"
                                    )

                                for i, landmark in enumerate(
                                    results["landmarks"]
                                ):
                                    with st.expander(
                                        f"Miejsce {i+1}: {landmark.description}"
                                    ):
                                        st.write(
                                            f"**Nazwa miejsca:** {landmark.description}"
                                        )
                                        st.write(
                                            f"**Pewność rozpoznania:** {landmark.score:.2%}"
                                        )

                                        if landmark.locations:
                                            location = landmark.locations[
                                                0
                                            ].lat_lng
                                            st.write(
                                                "**Współrzędne geograficzne:**"
                                            )
                                            st.write(
                                                f"  • Szerokość: {location.latitude:.6f}°"
                                            )
                                            st.write(
                                                f"  • Długość: {location.longitude:.6f}°"
                                            )

                                            # Link do Google Maps
                                            maps_url = f"https://www.google.com/maps?q={location.latitude},{location.longitude}"
                                            st.markdown(
                                                f"**[🗺️ Zobacz na mapie Google]({maps_url})**"
                                            )

                                        # Dodatkowe informacje o bounding box jeśli dostępne
                                        if (
                                            hasattr(landmark, "bounding_poly")
                                            and landmark.bounding_poly
                                        ):
                                            st.write(
                                                "**Pozycja na obrazie:** Wykryto obszar zawierający miejsce"
                                            )
                            elif "landmarks" in results:
                                st.markdown("### 🏛️ Detekcja znaków/miejsc")
                                st.info(
                                    "Nie znaleziono znanych miejsc lub zabytków na obrazie"
                                )

                            # Podsumowanie
                            st.markdown("---")
                            st.markdown("### 📊 Podsumowanie analizy")

                            # Przygotuj dane podsumowania
                            summary_data = []
                            total_results = 0

                            if "faces" in results:
                                face_count = len(results["faces"])
                                summary_data.append(
                                    {
                                        "🔍 Typ analizy": "👤 Detekcja twarzy",
                                        "📊 Liczba wyników": face_count,
                                        "✅ Status": (
                                            "Znaleziono"
                                            if face_count > 0
                                            else "Brak wyników"
                                        ),
                                    }
                                )
                                total_results += face_count

                            if "texts" in results:
                                text_count = len(results["texts"])
                                # Odejmij 1, bo pierwszy element to cały tekst
                                text_elements = (
                                    max(0, text_count - 1)
                                    if text_count > 0
                                    else 0
                                )
                                summary_data.append(
                                    {
                                        "🔍 Typ analizy": "📝 Detekcja tekstu (OCR)",
                                        "📊 Liczba wyników": text_elements,
                                        "✅ Status": (
                                            "Znaleziono tekst"
                                            if text_count > 0
                                            else "Brak tekstu"
                                        ),
                                    }
                                )
                                total_results += text_elements

                            if "objects" in results:
                                object_count = len(results["objects"])
                                summary_data.append(
                                    {
                                        "🔍 Typ analizy": "🎯 Detekcja obiektów",
                                        "📊 Liczba wyników": object_count,
                                        "✅ Status": (
                                            "Znaleziono"
                                            if object_count > 0
                                            else "Brak wyników"
                                        ),
                                    }
                                )
                                total_results += object_count

                            if "colors" in results and results["colors"]:
                                color_count = (
                                    len(
                                        results[
                                            "colors"
                                        ].dominant_colors.colors
                                    )
                                    if results["colors"].dominant_colors
                                    else 0
                                )
                                summary_data.append(
                                    {
                                        "🔍 Typ analizy": "🎨 Analiza kolorów",
                                        "📊 Liczba wyników": color_count,
                                        "✅ Status": (
                                            "Przeanalizowano"
                                            if color_count > 0
                                            else "Brak danych"
                                        ),
                                    }
                                )

                            if "landmarks" in results:
                                landmark_count = len(results["landmarks"])
                                summary_data.append(
                                    {
                                        "🔍 Typ analizy": "🏛️ Detekcja miejsc",
                                        "📊 Liczba wyników": landmark_count,
                                        "✅ Status": (
                                            "Znaleziono"
                                            if landmark_count > 0
                                            else "Brak wyników"
                                        ),
                                    }
                                )
                                total_results += landmark_count

                            if summary_data:
                                import pandas as pd

                                df = pd.DataFrame(summary_data)
                                st.dataframe(df, use_container_width=True)

                                # Ogólne statystyki
                                st.markdown("#### 📈 Ogólne statystyki:")
                                col1, col2, col3 = st.columns(3)
                                with col1:
                                    st.metric(
                                        "Łączna liczba wykrytych elementów",
                                        total_results,
                                    )
                                with col2:
                                    st.metric(
                                        "Wykonane analizy", len(summary_data)
                                    )
                                with col3:
                                    successful_analyses = sum(
                                        1
                                        for item in summary_data
                                        if "Znaleziono" in item["✅ Status"]
                                        or "Przeanalizowano"
                                        in item["✅ Status"]
                                    )
                                    st.metric(
                                        "Udane analizy", successful_analyses
                                    )

                        except Exception as vision_error:
                            st.error(
                                f"Błąd podczas analizy obrazu: {str(vision_error)}"
                            )
                            st.info(
                                """
                            Możliwe przyczyny błędu:
                            1. API Cloud Vision nie jest włączone w projekcie Google Cloud
                            2. Konto usługi nie ma odpowiednich uprawnień (Cloud Vision API User)
                            3. Przekroczony limit zapytań lub quota
                            4. Nieobsługiwany format obrazu
                            
                            Spróbuj:
                            - Włączyć Cloud Vision API w konsoli Google Cloud
                            - Nadać odpowiednie uprawnienia kontu usługi
                            - Sprawdzić limity i quota w konsoli
                            - Użyć obrazu w formacie JPG, JPEG lub PNG
                            """
                            )

    except Exception as e:
        st.error(f"Wystąpił błąd podczas inicjalizacji: {str(e)}")
        st.info(
            """
        Aby korzystać z Vision AI:
        
        1. Upewnij się, że plik credentials.json istnieje w katalogu głównym
        2. Włącz Cloud Vision API w konsoli Google Cloud
        3. Nadaj kontu usługi rolę "Cloud Vision API User"
        4. Zainstaluj wymagane biblioteki: pip install google-cloud-vision
        """
        )

    #  NATURAL LANGUAGE API - Cloud Natural Language API
# elif choice == "Natural Language API":
#    st.subheader("Analiza tekstu")
#    st.info("Tutaj możesz dodać kod integracji z Cloud Natural Language API.")

elif choice == "Natural Language API":
    st.subheader("Analiza tekstu - Natural Language API")

    # Importy dla Natural Language API
    from google.cloud import language_v1
    from google.oauth2 import service_account
    import os
    import json
    import re
    import pandas as pd
    from collections import Counter

    # Funkcje pomocnicze do analizy tekstu
    def get_text_statistics(text):
        """Oblicza podstawowe statystyki tekstu"""
        words = text.split()
        sentences = re.split(r"[.!?]+", text)
        sentences = [s.strip() for s in sentences if s.strip()]
        paragraphs = text.split("\n\n")
        paragraphs = [p.strip() for p in paragraphs if p.strip()]

        # Liczenie znaków
        char_count = len(text)
        char_count_no_spaces = len(text.replace(" ", ""))

        # Liczenie linii
        lines = text.split("\n")
        line_count = len(lines)

        # Średnia długość słowa
        avg_word_length = (
            sum(len(word) for word in words) / len(words) if words else 0
        )

        # Średnia długość zdania
        avg_sentence_length = len(words) / len(sentences) if sentences else 0

        return {
            "char_count": char_count,
            "char_count_no_spaces": char_count_no_spaces,
            "word_count": len(words),
            "sentence_count": len(sentences),
            "paragraph_count": len(paragraphs),
            "line_count": line_count,
            "avg_word_length": avg_word_length,
            "avg_sentence_length": avg_sentence_length,
        }

    def get_word_frequency(text, top_n=10):
        """Zwraca najczęściej występujące słowa"""
        # Usuń znaki interpunkcyjne i zamień na małe litery
        words = re.findall(r"\b\w+\b", text.lower())

        # Usuń popularne polskie słowa funkcyjne
        stop_words = {
            "i",
            "a",
            "o",
            "z",
            "w",
            "na",
            "do",
            "że",
            "się",
            "nie",
            "to",
            "jest",
            "jak",
            "ale",
            "czy",
            "już",
            "tylko",
            "bardzo",
            "może",
            "być",
            "ma",
            "po",
            "od",
            "dla",
            "przez",
            "ze",
            "co",
            "jego",
            "jej",
            "ich",
            "tym",
            "tej",
            "te",
            "ta",
            "ten",
            "oraz",
            "lub",
            "gdy",
            "więc",
            "także",
            "też",
            "tak",
            "gdzie",
            "który",
            "która",
        }

        filtered_words = [
            word for word in words if word not in stop_words and len(word) > 2
        ]
        return Counter(filtered_words).most_common(top_n)

    def translate_entity_type(entity_type):
        """Tłumaczy typy encji na język polski"""
        translations = {
            "PERSON": "Osoba",
            "LOCATION": "Miejsce",
            "ORGANIZATION": "Organizacja",
            "EVENT": "Wydarzenie",
            "WORK_OF_ART": "Dzieło sztuki",
            "CONSUMER_GOOD": "Produkt konsumencki",
            "OTHER": "Inne",
            "PHONE_NUMBER": "Numer telefonu",
            "ADDRESS": "Adres",
            "DATE": "Data",
            "NUMBER": "Liczba",
            "PRICE": "Cena",
        }
        return translations.get(entity_type, entity_type)

    def detect_text_language(text):
        """Prosta detekcja języka na podstawie polskich znaków i słów"""
        polish_chars = set("ąćęłńóśźż")
        polish_words = {
            "i",
            "w",
            "na",
            "do",
            "że",
            "się",
            "nie",
            "to",
            "jest",
            "jak",
            "ale",
            "czy",
            "już",
            "tylko",
            "bardzo",
            "może",
            "być",
        }

        text_lower = text.lower()

        # Sprawdź polskie znaki
        has_polish_chars = any(char in polish_chars for char in text_lower)

        # Sprawdź polskie słowa
        words = set(text_lower.split())
        polish_word_count = len(words.intersection(polish_words))

        if has_polish_chars or polish_word_count >= 2:
            return "pl"
        return "en"

    def get_language_for_analysis(analysis_type):
        """Zwraca odpowiedni język dla danego typu analizy"""
        # Większość analiz Google Cloud Natural Language API nie obsługuje języka polskiego
        # Tylko analiza sentymentu obsługuje polski
        if analysis_type == "Analiza sentymentu":
            return "pl"  # Polski tylko dla analizy sentymentu
        return "en"  # Angielski dla pozostałych analiz

    try:
        # Ścieżka do pliku credentials.json
        credentials_path = os.path.join(os.getcwd(), "credentials.json")

        # Sprawdzenie, czy plik istnieje
        if not os.path.exists(credentials_path):
            st.error(
                f"Plik credentials.json nie istnieje w ścieżce: {credentials_path}"
            )
        else:
            # Utworzenie obiektu credentials
            credentials = (
                service_account.Credentials.from_service_account_file(
                    credentials_path
                )
            )

            # Ustawienie zmiennej środowiskowej dla tego procesu
            os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = credentials_path

            # Inicjalizacja session state dla tekstu
            if "text_content" not in st.session_state:
                st.session_state.text_content = ""

            # Funkcje callback dla przycisków
            def clear_text():
                st.session_state.text_content = ""
                st.session_state.text_analysis_input = ""

            def set_sample_text(text):
                st.session_state.text_content = text
                st.session_state.text_analysis_input = text

            # Interfejs użytkownika
            text_input = st.text_area(
                "Wprowadź tekst do analizy:",
                height=150,
                placeholder="Wpisz tutaj tekst, który chcesz przeanalizować...",
                key="text_analysis_input",
                value=st.session_state.text_content,
            )

            # Aktualizuj session state gdy użytkownik wpisuje tekst
            if text_input != st.session_state.text_content:
                st.session_state.text_content = text_input

            # Przyciski do zarządzania tekstem i szybkie statystyki
            if text_input.strip():
                col1, col2, col3, col4 = st.columns([1, 1, 1, 1])
                with col1:
                    if st.button(
                        "🗑️ Wyczyść tekst",
                        help="Usuń cały tekst z pola",
                        on_click=clear_text,
                    ):
                        pass
                with col2:
                    word_count = len(text_input.split())
                    st.metric("Słowa", word_count)
                with col3:
                    char_count = len(text_input)
                    st.metric("Znaki", char_count)
                with col4:
                    line_count = len(text_input.split("\n"))
                    st.metric("Linie", line_count)
            else:
                # Tylko przycisk czyszczenia gdy nie ma tekstu
                col1, col2 = st.columns([1, 3])
                with col1:
                    st.button(
                        "🗑️ Wyczyść tekst",
                        help="Usuń cały tekst z pola",
                        disabled=True,
                    )
                with col2:
                    st.info(
                        "💡 Wklej lub wpisz tekst powyżej, aby rozpocząć analizę"
                    )

            # Przykładowe teksty do szybkiego testowania
            with st.expander("📝 Przykładowe teksty do testowania"):
                st.markdown("**Kliknij, aby wstawić przykładowy tekst:**")

                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("**🇵🇱 Teksty polskie:**")
                    st.button(
                        "Pozytywny tekst PL",
                        help="Wstaw pozytywny tekst polski",
                        on_click=set_sample_text,
                        args=(
                            "Dzisiaj jest piękny dzień! Słońce świeci, ptaki śpiewają, a ja czuję się wspaniale. Życie jest piękne i pełne możliwości. Cieszę się każdą chwilą i jestem wdzięczny za wszystko, co mam.",
                        ),
                    )

                    st.button(
                        "Negatywny tekst PL",
                        help="Wstaw negatywny tekst polski",
                        on_click=set_sample_text,
                        args=(
                            "To był okropny dzień. Wszystko poszło nie tak, jak planowałem. Jestem bardzo zmęczony i zniechęcony. Pogoda jest ponura, a ja czuję się smutny i przygnębiony. Nic nie idzie po mojej myśli.",
                        ),
                    )

                    st.button(
                        "Neutralny tekst PL",
                        help="Wstaw neutralny tekst polski",
                        on_click=set_sample_text,
                        args=(
                            "Warszawa jest stolicą Polski. Miasto liczy około 1,8 miliona mieszkańców. Znajduje się nad Wisłą w centralnej części kraju. Jest ważnym ośrodkiem gospodarczym, kulturalnym i naukowym.",
                        ),
                    )

                with col2:
                    st.markdown("**🇺🇸 Teksty angielskie:**")
                    st.button(
                        "Positive text EN",
                        help="Wstaw pozytywny tekst angielski",
                        on_click=set_sample_text,
                        args=(
                            "Today is a wonderful day! The sun is shining, birds are singing, and I feel amazing. Life is beautiful and full of opportunities. I'm grateful for everything I have and excited about the future.",
                        ),
                    )

                    st.button(
                        "Negative text EN",
                        help="Wstaw negatywny tekst angielski",
                        on_click=set_sample_text,
                        args=(
                            "This has been a terrible day. Everything went wrong and I'm feeling very frustrated. The weather is gloomy and I'm sad and disappointed. Nothing seems to be going my way today.",
                        ),
                    )

                    st.button(
                        "Business text EN",
                        help="Wstaw tekst biznesowy angielski",
                        on_click=set_sample_text,
                        args=(
                            "Apple Inc. is an American multinational technology company headquartered in Cupertino, California. The company designs, develops, and sells consumer electronics, computer software, and online services. Apple was founded by Steve Jobs, Steve Wozniak, and Ronald Wayne in April 1976.",
                        ),
                    )

            # Wybór typu analizy z opisami
            analysis_options = {
                "Podstawowe statystyki": "Liczba słów, znaków, zdań i inne podstawowe metryki (działa z polskim tekstem)",
                "Analiza sentymentu": "Określenie emocjonalnego wydźwięku tekstu (obsługuje język polski)",
                "Analiza encji": "Wykrywanie osób, miejsc, organizacji (tylko język angielski)",
                "Analiza składni": "Analiza części mowy i struktury gramatycznej (tylko język angielski)",
                "Klasyfikacja treści": "Automatyczne przypisanie kategorii tematycznych (tylko język angielski)",
                "Kompleksowa analiza": "Wszystkie dostępne analizy w jednym raporcie",
            }

            analysis_type = st.selectbox(
                "Wybierz typ analizy:",
                list(analysis_options.keys()),
                format_func=lambda x: f"{x} - {analysis_options[x]}",
            )

            # Ostrzeżenia o ograniczeniach językowych
            if analysis_type in [
                "Analiza encji",
                "Analiza składni",
                "Klasyfikacja treści",
            ]:
                st.warning(
                    "⚠️ Ta analiza jest dostępna tylko dla tekstów w języku angielskim ze względu na ograniczenia Google Cloud Natural Language API."
                )
                st.info(
                    "💡 Dla tekstów polskich dostępne są: Podstawowe statystyki i Analiza sentymentu."
                )
            elif analysis_type == "Kompleksowa analiza":
                st.info(
                    "ℹ️ W kompleksowej analizie: Podstawowe statystyki i Analiza sentymentu będą wykonane dla polskiego tekstu, pozostałe analizy wymagają tekstu angielskiego."
                )

            # Automatyczna detekcja języka
            if text_input.strip():
                detected_lang = detect_text_language(text_input)
                if detected_lang == "pl":
                    st.info(
                        "🇵🇱 Wykryto tekst w języku polskim. Dostępne analizy: Podstawowe statystyki i Analiza sentymentu."
                    )
                else:
                    st.info(
                        "🇺🇸 Wykryto tekst w języku angielskim. Dostępne są wszystkie typy analiz."
                    )

            if st.button("🔍 Analizuj tekst", type="primary"):
                if text_input.strip():
                    with st.spinner("Analizowanie tekstu..."):
                        try:
                            # Podstawowe statystyki (zawsze wykonywane)
                            stats = get_text_statistics(text_input)

                            if (
                                analysis_type == "Podstawowe statystyki"
                                or analysis_type == "Kompleksowa analiza"
                            ):
                                st.markdown(
                                    "### 📊 Podstawowe statystyki tekstu"
                                )

                                # Wyświetl statystyki w kolumnach
                                col1, col2, col3, col4 = st.columns(4)
                                with col1:
                                    st.metric(
                                        "Liczba znaków", stats["char_count"]
                                    )
                                    st.metric(
                                        "Znaki bez spacji",
                                        stats["char_count_no_spaces"],
                                    )
                                with col2:
                                    st.metric(
                                        "Liczba słów", stats["word_count"]
                                    )
                                    st.metric(
                                        "Liczba zdań", stats["sentence_count"]
                                    )
                                with col3:
                                    st.metric(
                                        "Liczba akapitów",
                                        stats["paragraph_count"],
                                    )
                                    st.metric(
                                        "Liczba linii", stats["line_count"]
                                    )
                                with col4:
                                    st.metric(
                                        "Śr. długość słowa",
                                        f"{stats['avg_word_length']:.1f}",
                                    )
                                    st.metric(
                                        "Śr. słów w zdaniu",
                                        f"{stats['avg_sentence_length']:.1f}",
                                    )

                                # Najczęściej występujące słowa
                                st.markdown(
                                    "#### 🔤 Najczęściej występujące słowa"
                                )
                                word_freq = get_word_frequency(text_input)
                                if word_freq:
                                    freq_data = []
                                    for word, count in word_freq:
                                        percentage = (
                                            count / stats["word_count"]
                                        ) * 100
                                        freq_data.append(
                                            {
                                                "Słowo": word.capitalize(),
                                                "Liczba wystąpień": count,
                                                "Procent": f"{percentage:.1f}%",
                                            }
                                        )

                                    import pandas as pd

                                    df_freq = pd.DataFrame(freq_data)
                                    st.dataframe(
                                        df_freq, use_container_width=True
                                    )
                                else:
                                    st.info(
                                        "Nie znaleziono znaczących słów do analizy."
                                    )

                            # Inicjalizacja klienta Language API (tylko jeśli potrzebne)
                            if analysis_type != "Podstawowe statystyki":
                                client = language_v1.LanguageServiceClient(
                                    credentials=credentials
                                )

                                # Określ język dla analizy
                                language_code = get_language_for_analysis(
                                    analysis_type
                                )

                                # Przygotowanie dokumentu
                                document = language_v1.Document(
                                    content=text_input,
                                    type_=language_v1.Document.Type.PLAIN_TEXT,
                                    language=language_code,
                                )

                            # Analiza sentymentu
                            if (
                                analysis_type == "Analiza sentymentu"
                                or analysis_type == "Kompleksowa analiza"
                            ):
                                try:
                                    sentiment = client.analyze_sentiment(
                                        request={"document": document}
                                    ).document_sentiment

                                    st.markdown("### 😊 Analiza sentymentu")

                                    col1, col2 = st.columns(2)
                                    with col1:
                                        st.metric(
                                            "Ocena sentymentu",
                                            f"{sentiment.score:.3f}",
                                            help="Wartość od -1 (bardzo negatywny) do +1 (bardzo pozytywny)",
                                        )
                                    with col2:
                                        st.metric(
                                            "Siła sentymentu",
                                            f"{sentiment.magnitude:.3f}",
                                            help="Im wyższa wartość, tym silniejszy sentyment",
                                        )

                                    # Wizualizacja sentymentu
                                    if sentiment.score > 0.25:
                                        st.success(
                                            "🟢 Tekst ma pozytywny wydźwięk emocjonalny"
                                        )
                                        sentiment_desc = "Pozytywny"
                                    elif sentiment.score < -0.25:
                                        st.error(
                                            "🔴 Tekst ma negatywny wydźwięk emocjonalny"
                                        )
                                        sentiment_desc = "Negatywny"
                                    else:
                                        st.info(
                                            "🟡 Tekst ma neutralny wydźwięk emocjonalny"
                                        )
                                        sentiment_desc = "Neutralny"

                                    # Pasek postępu dla sentymentu
                                    progress_value = (
                                        sentiment.score + 1
                                    ) / 2  # Normalizacja do 0-1
                                    st.progress(progress_value)
                                    st.caption(
                                        f"Sentyment: {sentiment_desc} (Ocena: {sentiment.score:.3f})"
                                    )

                                except Exception as e:
                                    st.error(
                                        f"Błąd podczas analizy sentymentu: {str(e)}"
                                    )

                            # Analiza encji
                            if (
                                analysis_type == "Analiza encji"
                                or analysis_type == "Kompleksowa analiza"
                            ):
                                try:
                                    # Użyj dokumentu w języku angielskim
                                    en_document = language_v1.Document(
                                        content=text_input,
                                        type_=language_v1.Document.Type.PLAIN_TEXT,
                                        language="en",
                                    )

                                    entities = client.analyze_entities(
                                        request={"document": en_document}
                                    ).entities

                                    st.markdown("### 🏷️ Analiza encji")
                                    st.info(
                                        "Analiza wykonana dla języka angielskiego ze względu na ograniczenia API"
                                    )

                                    if entities:
                                        st.success(
                                            f"Wykryto {len(entities)} encji w tekście"
                                        )

                                        # Grupuj encje według typu
                                        entities_by_type = {}
                                        for entity in entities:
                                            entity_type = (
                                                translate_entity_type(
                                                    entity.type_.name
                                                )
                                            )
                                            if (
                                                entity_type
                                                not in entities_by_type
                                            ):
                                                entities_by_type[
                                                    entity_type
                                                ] = []
                                            entities_by_type[
                                                entity_type
                                            ].append(entity)

                                        # Wyświetl encje według typów
                                        for (
                                            entity_type,
                                            type_entities,
                                        ) in entities_by_type.items():
                                            with st.expander(
                                                f"{entity_type} ({len(type_entities)} elementów)"
                                            ):
                                                entity_data = []
                                                for entity in type_entities:
                                                    entity_info = {
                                                        "Nazwa": entity.name,
                                                        "Istotność": f"{entity.salience:.3f}",
                                                        "Typ": translate_entity_type(
                                                            entity.type_.name
                                                        ),
                                                    }

                                                    # Dodaj metadane jeśli dostępne
                                                    if entity.metadata:
                                                        metadata_str = ", ".join(
                                                            [
                                                                f"{k}: {v}"
                                                                for k, v in entity.metadata.items()
                                                            ]
                                                        )
                                                        entity_info[
                                                            "Metadane"
                                                        ] = metadata_str

                                                    entity_data.append(
                                                        entity_info
                                                    )

                                                import pandas as pd

                                                df_entities = pd.DataFrame(
                                                    entity_data
                                                )
                                                st.dataframe(
                                                    df_entities,
                                                    use_container_width=True,
                                                )
                                    else:
                                        st.info(
                                            "Nie wykryto żadnych encji w tekście."
                                        )

                                except Exception as e:
                                    st.error(
                                        f"Błąd podczas analizy encji: {str(e)}"
                                    )
                                    st.info(
                                        "Analiza encji wymaga tekstu w języku angielskim ze względu na ograniczenia Google Cloud Natural Language API."
                                    )

                            # Analiza składni
                            if (
                                analysis_type == "Analiza składni"
                                or analysis_type == "Kompleksowa analiza"
                            ):
                                try:
                                    # Użyj dokumentu w języku angielskim
                                    en_document = language_v1.Document(
                                        content=text_input,
                                        type_=language_v1.Document.Type.PLAIN_TEXT,
                                        language="en",
                                    )

                                    syntax_response = client.analyze_syntax(
                                        request={"document": en_document}
                                    )

                                    st.markdown("### 🔤 Analiza składni")
                                    st.info(
                                        "Analiza wykonana dla języka angielskiego ze względu na ograniczenia API"
                                    )

                                    if syntax_response.tokens:
                                        # Statystyki części mowy
                                        pos_counts = Counter()
                                        for token in syntax_response.tokens:
                                            # Bezpieczne pobieranie nazwy tagu
                                            tag_name = str(
                                                token.part_of_speech.tag
                                            )
                                            if hasattr(
                                                token.part_of_speech.tag,
                                                "name",
                                            ):
                                                tag_name = (
                                                    token.part_of_speech.tag.name
                                                )
                                            pos_counts[tag_name] += 1

                                        st.markdown("#### Części mowy:")
                                        pos_data = []
                                        for (
                                            pos,
                                            count,
                                        ) in pos_counts.most_common():
                                            percentage = (
                                                count
                                                / len(syntax_response.tokens)
                                            ) * 100
                                            pos_data.append(
                                                {
                                                    "Część mowy": pos,
                                                    "Liczba": count,
                                                    "Procent": f"{percentage:.1f}%",
                                                }
                                            )

                                        import pandas as pd

                                        df_pos = pd.DataFrame(pos_data)
                                        st.dataframe(
                                            df_pos, use_container_width=True
                                        )

                                        # Szczegółowa analiza tokenów
                                        with st.expander(
                                            f"Szczegółowa analiza tokenów ({len(syntax_response.tokens)} tokenów)"
                                        ):
                                            token_data = []
                                            for i, token in enumerate(
                                                syntax_response.tokens[:50]
                                            ):  # Pokaż pierwsze 50
                                                # Bezpieczne pobieranie nazwy tagu
                                                tag_name = str(
                                                    token.part_of_speech.tag
                                                )
                                                if hasattr(
                                                    token.part_of_speech.tag,
                                                    "name",
                                                ):
                                                    tag_name = (
                                                        token.part_of_speech.tag.name
                                                    )

                                                token_data.append(
                                                    {
                                                        "Nr": i + 1,
                                                        "Tekst": token.text.content,
                                                        "Część mowy": tag_name,
                                                        "Lemma": (
                                                            token.lemma
                                                            if hasattr(
                                                                token, "lemma"
                                                            )
                                                            else "N/A"
                                                        ),
                                                    }
                                                )

                                            df_tokens = pd.DataFrame(
                                                token_data
                                            )
                                            st.dataframe(
                                                df_tokens,
                                                use_container_width=True,
                                            )

                                            if (
                                                len(syntax_response.tokens)
                                                > 50
                                            ):
                                                st.info(
                                                    f"Pokazano pierwsze 50 z {len(syntax_response.tokens)} tokenów."
                                                )

                                except Exception as e:
                                    st.error(
                                        f"Błąd podczas analizy składni: {str(e)}"
                                    )
                                    st.info(
                                        "Analiza składni wymaga tekstu w języku angielskim."
                                    )

                            # Klasyfikacja treści
                            if (
                                analysis_type == "Klasyfikacja treści"
                                or analysis_type == "Kompleksowa analiza"
                            ):
                                try:
                                    # Użyj dokumentu w języku angielskim
                                    en_document = language_v1.Document(
                                        content=text_input,
                                        type_=language_v1.Document.Type.PLAIN_TEXT,
                                        language="en",
                                    )

                                    categories = client.classify_text(
                                        request={"document": en_document}
                                    ).categories

                                    st.markdown("### 📂 Klasyfikacja treści")
                                    st.info(
                                        "Analiza wykonana dla języka angielskiego ze względu na ograniczenia API"
                                    )

                                    if categories:
                                        st.success(
                                            f"Tekst został sklasyfikowany do {len(categories)} kategorii"
                                        )

                                        category_data = []
                                        for category in categories:
                                            category_data.append(
                                                {
                                                    "Kategoria": category.name,
                                                    "Pewność": f"{category.confidence:.3f}",
                                                    "Procent": f"{category.confidence * 100:.1f}%",
                                                }
                                            )

                                        import pandas as pd

                                        df_categories = pd.DataFrame(
                                            category_data
                                        )
                                        st.dataframe(
                                            df_categories,
                                            use_container_width=True,
                                        )

                                        # Wykres słupkowy kategorii
                                        if len(categories) > 1:
                                            st.bar_chart(
                                                df_categories.set_index(
                                                    "Kategoria"
                                                )["Pewność"].astype(float)
                                            )
                                    else:
                                        st.info(
                                            "Nie udało się sklasyfikować tekstu do żadnej kategorii."
                                        )
                                        st.caption(
                                            "Klasyfikacja wymaga co najmniej 20 słów tekstu."
                                        )

                                except Exception as e:
                                    st.warning(
                                        f"Nie można sklasyfikować tekstu: {str(e)}"
                                    )
                                    st.info(
                                        "Klasyfikacja treści wymaga co najmniej 20 słów tekstu w języku angielskim ze względu na ograniczenia Google Cloud Natural Language API."
                                    )

                            # Opcje eksportu wyników
                            st.markdown("---")
                            st.markdown("### 💾 Eksport wyników")

                            col1, col2, col3 = st.columns(3)
                            with col1:
                                if st.button(
                                    "📋 Kopiuj tekst",
                                    help="Skopiuj analizowany tekst",
                                ):
                                    show_copyable_text(
                                        text_input,
                                        "Analizowany tekst do skopiowania",
                                    )

                            with col2:
                                # Przygotuj podsumowanie do eksportu
                                export_summary = f"""ANALIZA TEKSTU - PODSUMOWANIE
{'='*50}

TEKST ANALIZOWANY:
{text_input[:200]}{'...' if len(text_input) > 200 else ''}

TYP ANALIZY: {analysis_type}
DATA ANALIZY: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}
WYKRYTY JĘZYK: {'Polski' if detect_text_language(text_input) == 'pl' else 'Angielski'}

PODSTAWOWE STATYSTYKI:
- Liczba znaków: {len(text_input)}
- Liczba słów: {len(text_input.split())}
- Liczba zdań: {len([s for s in text_input.replace('!', '.').replace('?', '.').split('.') if s.strip()])}
- Liczba linii: {len(text_input.split(chr(10)))}

WYNIKI ANALIZY:
{analysis_type} - wykonana pomyślnie
"""

                                st.download_button(
                                    label="📄 Pobierz raport",
                                    data=export_summary,
                                    file_name=f"analiza_tekstu_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.txt",
                                    mime="text/plain",
                                    help="Pobierz podsumowanie analizy jako plik tekstowy",
                                )

                            with col3:
                                if st.button(
                                    "🔄 Nowa analiza",
                                    help="Wyczyść wyniki i rozpocznij nową analizę",
                                    on_click=clear_text,
                                ):
                                    pass

                        except Exception as api_error:
                            st.error(
                                f"Błąd podczas komunikacji z API: {str(api_error)}"
                            )
                            st.info(
                                """
                            Możliwe przyczyny błędu:
                            1. API Natural Language nie jest włączone w projekcie Google Cloud
                            2. Konto usługi nie ma odpowiednich uprawnień
                            3. Przekroczony limit zapytań lub quota
                            4. Nieobsługiwany język dla wybranego typu analizy
                            
                            Spróbuj:
                            - Włączyć Cloud Natural Language API w konsoli Google Cloud
                            - Nadać odpowiednie uprawnienia kontu usługi
                            - Sprawdzić limity i quota w konsoli
                            - Dla analizy składni użyć tekstu w języku angielskim
                            """
                            )
                else:
                    st.warning("⚠️ Wprowadź tekst do analizy.")

    except Exception as e:
        st.error(f"Wystąpił błąd podczas inicjalizacji: {str(e)}")
        st.info(
            """
        Aby korzystać z Natural Language API:
        
        1. Upewnij się, że plik credentials.json istnieje w katalogu głównym
        2. Włącz Cloud Natural Language API w konsoli Google Cloud
        3. Nadaj kontu usługi rolę "Cloud Natural Language API User"
        4. Zainstaluj wymagane biblioteki: pip install google-cloud-language
        
        1. Upewnij się, że plik credentials.json zawiera poprawne dane uwierzytelniające Google Cloud.
        2. Sprawdź, czy ścieżka do pliku credentials.json jest poprawna.
        3. Upewnij się, że masz zainstalowany pakiet google-auth: pip install google-auth
        """
        )

    #  TEXT-TO-SPEECH - Cloud Text-to-Speech API
# elif choice == "Text-to-Speech":
#    st.subheader("Generowanie mowy z tekstu")
#    st.info("Tutaj możesz dodać kod integracji z Cloud Text-to-Speech API.")

elif choice == "Text-to-Speech":
    st.subheader("🔊 Generowanie mowy z tekstu - Text-to-Speech API")

    # Importy dla Text-to-Speech
    from google.cloud import texttospeech
    from google.oauth2 import service_account
    import os
    import json
    import pandas as pd
    import datetime

    # Funkcje pomocnicze
    def calculate_text_bytes(text):
        """Oblicza liczbę bajtów w tekście UTF-8"""
        return len(text.encode("utf-8"))

    def split_text_by_bytes(text, max_bytes=4500):
        """Dzieli tekst na fragmenty nieprzekraczające limitu bajtów"""
        if calculate_text_bytes(text) <= max_bytes:
            return [text]

        # Dziel tekst na zdania
        sentences = []
        for delimiter in [". ", "! ", "? ", ".\n", "!\n", "?\n"]:
            if delimiter in text:
                parts = text.split(delimiter)
                for i, part in enumerate(parts[:-1]):
                    sentences.append(part + delimiter.strip())
                if parts[-1].strip():
                    sentences.append(parts[-1])
                break
        else:
            # Jeśli nie ma zdań, dziel na słowa
            words = text.split()
            sentences = [
                " ".join(words[i : i + 50]) for i in range(0, len(words), 50)
            ]

        # Grupuj zdania w fragmenty nieprzekraczające limitu
        chunks = []
        current_chunk = ""

        for sentence in sentences:
            test_chunk = (
                current_chunk + (" " if current_chunk else "") + sentence
            )
            if calculate_text_bytes(test_chunk) <= max_bytes:
                current_chunk = test_chunk
            else:
                if current_chunk:
                    chunks.append(current_chunk)
                current_chunk = sentence

        if current_chunk:
            chunks.append(current_chunk)

        return chunks

    def get_available_voices(client, language_code):
        """Pobiera dostępne głosy dla danego języka"""
        try:
            voices = client.list_voices(language_code=language_code)
            return [
                (voice.name, voice.ssml_gender.name) for voice in voices.voices
            ]
        except Exception as e:
            st.error(f"Błąd podczas pobierania głosów: {e}")
            return []

    try:
        # Ścieżka do pliku credentials.json
        credentials_path = os.path.join(os.getcwd(), "credentials.json")

        # Sprawdzenie, czy plik istnieje
        if not os.path.exists(credentials_path):
            st.error(
                f"Plik credentials.json nie istnieje w ścieżce: {credentials_path}"
            )
        else:
            # Utworzenie obiektu credentials
            credentials = (
                service_account.Credentials.from_service_account_file(
                    credentials_path
                )
            )

            # Ustawienie zmiennej środowiskowej dla tego procesu
            os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = credentials_path

            # Inicjalizacja session state dla tekstu TTS
            if "tts_text_content" not in st.session_state:
                st.session_state.tts_text_content = ""

            # Funkcje callback
            def clear_tts_text():
                st.session_state.tts_text_content = ""
                st.session_state.tts_text_input = ""

            def set_tts_sample_text(text):
                st.session_state.tts_text_content = text
                st.session_state.tts_text_input = text

            # Interfejs użytkownika
            text_input = st.text_area(
                "Wprowadź tekst do zamiany na mowę:",
                height=150,
                placeholder="Wpisz lub wklej tekst, który chcesz zamienić na mowę...",
                key="tts_text_input",
                value=st.session_state.tts_text_content,
            )

            # Aktualizuj session state
            if text_input != st.session_state.tts_text_content:
                st.session_state.tts_text_content = text_input

            # Walidacja długości tekstu
            if text_input.strip():
                text_bytes = calculate_text_bytes(text_input)
                text_chars = len(text_input)
                text_words = len(text_input.split())

                # Statystyki tekstu
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Znaki", text_chars)
                with col2:
                    st.metric("Słowa", text_words)
                with col3:
                    st.metric("Bajty", text_bytes)
                with col4:
                    if text_bytes > 5000:
                        st.metric(
                            "Status", "⚠️ Za długi", delta="Przekroczono limit"
                        )
                    elif text_bytes > 4500:
                        st.metric("Status", "⚡ Blisko limitu", delta="Uwaga")
                    else:
                        st.metric("Status", "✅ OK", delta="W limicie")

                # Ostrzeżenie o limicie
                if text_bytes > 5000:
                    st.error(
                        f"⚠️ Tekst jest za długi ({text_bytes} bajtów). Limit Google Text-to-Speech to 5000 bajtów."
                    )
                    st.info(
                        "💡 Tekst zostanie automatycznie podzielony na mniejsze fragmenty podczas generowania."
                    )
                elif text_bytes > 4500:
                    st.warning(
                        f"⚡ Tekst zbliża się do limitu ({text_bytes}/5000 bajtów)."
                    )

                # Przycisk czyszczenia
                if st.button(
                    "🗑️ Wyczyść tekst",
                    help="Usuń cały tekst",
                    on_click=clear_tts_text,
                ):
                    pass
            else:
                st.info(
                    "💡 Wklej lub wpisz tekst powyżej, aby rozpocząć generowanie mowy"
                )
                st.button("🗑️ Wyczyść tekst", disabled=True)

            # Przykładowe teksty
            with st.expander("📝 Przykładowe teksty do testowania"):
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("**🇵🇱 Teksty polskie:**")
                    st.button(
                        "Krótki tekst PL",
                        help="Krótki tekst polski",
                        on_click=set_tts_sample_text,
                        args=(
                            "Witaj! To jest przykład polskiego tekstu do zamiany na mowę. Technologia text-to-speech pozwala na automatyczne generowanie naturalnie brzmiącej mowy z tekstu.",
                        ),
                    )

                    st.button(
                        "Dłuższy tekst PL",
                        help="Dłuższy tekst polski",
                        on_click=set_tts_sample_text,
                        args=(
                            "Sztuczna inteligencja to dziedzina informatyki, która zajmuje się tworzeniem systemów zdolnych do wykonywania zadań wymagających inteligencji. Obejmuje to uczenie maszynowe, przetwarzanie języka naturalnego, rozpoznawanie obrazów i wiele innych technologii. Współczesne systemy AI znajdują zastosowanie w medycynie, transporcie, finansach i wielu innych dziedzinach życia.",
                        ),
                    )

                with col2:
                    st.markdown("**🇺🇸 Teksty angielskie:**")
                    st.button(
                        "Short text EN",
                        help="Krótki tekst angielski",
                        on_click=set_tts_sample_text,
                        args=(
                            "Hello! This is an example of English text for text-to-speech conversion. Modern TTS technology can generate natural-sounding speech from written text.",
                        ),
                    )

                    st.button(
                        "Technical text EN",
                        help="Tekst techniczny angielski",
                        on_click=set_tts_sample_text,
                        args=(
                            "Google Cloud Text-to-Speech API enables developers to synthesize natural-sounding speech with over 100 voices, available in multiple languages and variants. It applies groundbreaking research in speech synthesis and Google's powerful neural networks.",
                        ),
                    )

            # Konfiguracja głosu i audio
            st.markdown("### ⚙️ Konfiguracja głosu")

            col1, col2 = st.columns(2)

            with col1:
                # Wybór języka z opisami
                language_options = {
                    "pl-PL": "🇵🇱 Polski",
                    "en-US": "🇺🇸 Angielski (USA)",
                    "en-GB": "🇬🇧 Angielski (UK)",
                    "de-DE": "🇩🇪 Niemiecki",
                    "fr-FR": "🇫🇷 Francuski",
                    "es-ES": "🇪🇸 Hiszpański",
                    "it-IT": "🇮🇹 Włoski",
                    "ja-JP": "🇯🇵 Japoński",
                    "ko-KR": "🇰🇷 Koreański",
                    "zh-CN": "🇨🇳 Chiński (uproszczony)",
                }

                language = st.selectbox(
                    "Wybierz język:",
                    list(language_options.keys()),
                    format_func=lambda x: language_options[x],
                )

            with col2:
                voice_gender = st.radio(
                    "Wybierz płeć głosu:",
                    ["Żeński", "Męski", "Neutralny"],
                    help="Dostępność zależy od wybranego języka",
                )

            # Mapowanie płci głosu
            gender_map = {
                "Męski": texttospeech.SsmlVoiceGender.MALE,
                "Żeński": texttospeech.SsmlVoiceGender.FEMALE,
                "Neutralny": texttospeech.SsmlVoiceGender.NEUTRAL,
            }

            # Zaawansowane opcje audio
            with st.expander("🎛️ Zaawansowane opcje audio"):
                col1, col2, col3 = st.columns(3)

                with col1:
                    audio_format = st.selectbox(
                        "Format audio:",
                        ["MP3", "WAV", "OGG"],
                        help="MP3 - uniwersalny, WAV - najwyższa jakość, OGG - dobra kompresja",
                    )

                with col2:
                    speaking_rate = st.slider(
                        "Szybkość mówienia:",
                        min_value=0.25,
                        max_value=4.0,
                        value=1.0,
                        step=0.05,
                        help="1.0 = normalna szybkość",
                    )

                with col3:
                    pitch = st.slider(
                        "Wysokość głosu:",
                        min_value=-20.0,
                        max_value=20.0,
                        value=0.0,
                        step=1.0,
                        help="0 = normalna wysokość",
                    )

                # Dodatkowe opcje
                volume_gain_db = st.slider(
                    "Głośność (dB):",
                    min_value=-96.0,
                    max_value=16.0,
                    value=0.0,
                    step=1.0,
                    help="Regulacja głośności w decybelach",
                )

            # Mapowanie formatu audio
            format_map = {
                "MP3": texttospeech.AudioEncoding.MP3,
                "WAV": texttospeech.AudioEncoding.LINEAR16,
                "OGG": texttospeech.AudioEncoding.OGG_OPUS,
            }

            # Przycisk generowania
            if st.button(
                "🎤 Generuj mowę",
                type="primary",
                disabled=not text_input.strip(),
            ):
                if text_input.strip():
                    with st.spinner("Generowanie mowy..."):
                        try:
                            # Inicjalizacja klienta Text-to-Speech
                            client = texttospeech.TextToSpeechClient(
                                credentials=credentials
                            )

                            # Sprawdź czy tekst przekracza limit
                            text_bytes = calculate_text_bytes(text_input)

                            if text_bytes > 5000:
                                # Podziel tekst na fragmenty
                                st.info(
                                    f"📝 Tekst jest za długi ({text_bytes} bajtów). Dzielę na fragmenty..."
                                )
                                text_chunks = split_text_by_bytes(text_input)
                                st.info(
                                    f"🔄 Podzielono na {len(text_chunks)} fragmentów"
                                )

                                audio_files = []

                                # Generuj audio dla każdego fragmentu
                                for i, chunk in enumerate(text_chunks):
                                    st.write(
                                        f"Generuję fragment {i+1}/{len(text_chunks)}..."
                                    )

                                    # Przygotowanie tekstu
                                    synthesis_input = (
                                        texttospeech.SynthesisInput(text=chunk)
                                    )

                                    # Konfiguracja głosu
                                    voice = texttospeech.VoiceSelectionParams(
                                        language_code=language,
                                        ssml_gender=gender_map[voice_gender],
                                    )

                                    # Konfiguracja audio
                                    audio_config = texttospeech.AudioConfig(
                                        audio_encoding=format_map[
                                            audio_format
                                        ],
                                        speaking_rate=speaking_rate,
                                        pitch=pitch,
                                        volume_gain_db=volume_gain_db,
                                    )

                                    # Generowanie mowy
                                    response = client.synthesize_speech(
                                        input=synthesis_input,
                                        voice=voice,
                                        audio_config=audio_config,
                                    )

                                    # Zapisz fragment
                                    file_extension = audio_format.lower()
                                    audio_file = (
                                        f"fragment_{i+1}.{file_extension}"
                                    )
                                    with open(audio_file, "wb") as out:
                                        out.write(response.audio_content)

                                    audio_files.append(audio_file)

                                # Wyświetl wszystkie fragmenty
                                st.success(
                                    f"✅ Wygenerowano {len(audio_files)} fragmentów audio"
                                )

                                for i, audio_file in enumerate(audio_files):
                                    st.markdown(f"**Fragment {i+1}:**")
                                    st.audio(audio_file)

                                    # Przycisk pobierania dla każdego fragmentu
                                    with open(audio_file, "rb") as file:
                                        st.download_button(
                                            label=f"📥 Pobierz fragment {i+1}",
                                            data=file,
                                            file_name=f"mowa_fragment_{i+1}.{file_extension}",
                                            mime=f"audio/{file_extension}",
                                            key=f"download_{i}",
                                        )

                                # Informacja o Long Audio API
                                st.info(
                                    """
                                💡 **Dla bardzo długich tekstów** rozważ użycie Long Audio API:
                                - Obsługuje teksty do 1 miliona znaków
                                - Lepsze dla książek, artykułów, długich dokumentów
                                - Więcej informacji: https://cloud.google.com/text-to-speech/docs/create-audio-text-long-audio-synthesis
                                """
                                )

                            else:
                                # Standardowe generowanie dla krótkich tekstów
                                # Przygotowanie tekstu
                                synthesis_input = texttospeech.SynthesisInput(
                                    text=text_input
                                )

                                # Konfiguracja głosu
                                voice = texttospeech.VoiceSelectionParams(
                                    language_code=language,
                                    ssml_gender=gender_map[voice_gender],
                                )

                                # Konfiguracja audio
                                audio_config = texttospeech.AudioConfig(
                                    audio_encoding=format_map[audio_format],
                                    speaking_rate=speaking_rate,
                                    pitch=pitch,
                                    volume_gain_db=volume_gain_db,
                                )

                                # Generowanie mowy
                                response = client.synthesize_speech(
                                    input=synthesis_input,
                                    voice=voice,
                                    audio_config=audio_config,
                                )

                                # Zapisanie audio
                                file_extension = audio_format.lower()
                                audio_file = f"output.{file_extension}"
                                with open(audio_file, "wb") as out:
                                    out.write(response.audio_content)

                                # Wyświetlenie wyników
                                st.success(
                                    "✅ Mowa została wygenerowana pomyślnie!"
                                )

                                # Informacje o wygenerowanym audio
                                col1, col2, col3 = st.columns(3)
                                with col1:
                                    st.metric("Format", audio_format)
                                with col2:
                                    st.metric(
                                        "Język", language_options[language]
                                    )
                                with col3:
                                    st.metric("Płeć głosu", voice_gender)

                                # Odtwarzacz audio
                                st.markdown("### 🎵 Odtwarzacz audio")
                                st.audio(audio_file)

                                # Przycisk pobierania
                                with open(audio_file, "rb") as file:
                                    st.download_button(
                                        label="📥 Pobierz plik audio",
                                        data=file,
                                        file_name=f"wygenerowana_mowa_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.{file_extension}",
                                        mime=f"audio/{file_extension}",
                                        help="Pobierz wygenerowany plik audio",
                                    )

                                # Dodatkowe informacje
                                with st.expander(
                                    "ℹ️ Informacje o wygenerowanym audio"
                                ):
                                    st.write(
                                        f"**Tekst:** {text_input[:100]}{'...' if len(text_input) > 100 else ''}"
                                    )
                                    st.write(
                                        f"**Długość tekstu:** {len(text_input)} znaków, {text_bytes} bajtów"
                                    )
                                    st.write(
                                        f"**Język:** {language_options[language]}"
                                    )
                                    st.write(f"**Płeć głosu:** {voice_gender}")
                                    st.write(
                                        f"**Format audio:** {audio_format}"
                                    )
                                    st.write(
                                        f"**Szybkość mówienia:** {speaking_rate}x"
                                    )
                                    st.write(
                                        f"**Wysokość głosu:** {pitch:+.1f}"
                                    )
                                    st.write(
                                        f"**Głośność:** {volume_gain_db:+.1f} dB"
                                    )

                        except Exception as tts_error:
                            st.error(
                                f"❌ Błąd podczas generowania mowy: {str(tts_error)}"
                            )

                            if "5000 bytes" in str(tts_error):
                                st.info(
                                    """
                                🔧 **Rozwiązania dla błędu limitu 5000 bajtów:**
                                1. Skróć tekst do maksymalnie ~1200 słów
                                2. Podziel tekst na mniejsze fragmenty
                                3. Usuń zbędne spacje i znaki
                                4. Rozważ użycie Long Audio API dla długich tekstów
                                """
                                )
                            else:
                                st.info(
                                    """
                                🔧 **Możliwe przyczyny błędu:**
                                1. Problemy z uwierzytelnianiem
                                2. Nieobsługiwany język lub głos
                                3. Problemy z połączeniem internetowym
                                4. Przekroczenie limitów API
                                """
                                )

                else:
                    st.warning("⚠️ Wprowadź tekst do zamiany na mowę.")

    except Exception as e:
        st.error(f"❌ Wystąpił błąd podczas inicjalizacji: {str(e)}")
        st.info(
            """
        🔧 **Aby rozwiązać problem:**
        
        1. **Plik credentials.json:** Upewnij się, że plik istnieje i zawiera poprawne dane
        2. **API Text-to-Speech:** Włącz Cloud Text-to-Speech API w konsoli Google Cloud
        3. **Uprawnienia:** Nadaj kontu usługi rolę "Cloud Text-to-Speech User"
        4. **Biblioteki:** Zainstaluj wymagane pakiety: `pip install google-cloud-texttospeech`
        5. **Quota:** Sprawdź limity i quota w konsoli Google Cloud
        """
        )
