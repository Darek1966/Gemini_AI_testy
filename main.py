import subprocess
import os

if __name__ == "__main__":
    # Ustaw zmienne środowiskowe potrzebne dla Streamlit
    os.environ["STREAMLIT_SERVER_PORT"] = "9999"
    os.environ["STREAMLIT_SERVER_ADDRESS"] = "localhost"
    os.environ["STREAMLIT_SERVER_ENABLE_CORS"] = "true"
    os.environ["STREAMLIT_SERVER_ENABLE_XSRF_PROTECTION"] = "false"
    os.environ["STREAMLIT_SERVER_HEADLESS"] = "false"

    # Uruchom aplikację Streamlit
    subprocess.run(
        [
            "streamlit",
            "run",
            "streamlit_app.py",
            "--server.port",
            "9999",
            "--server.address",
            "localhost",
        ]
    )
