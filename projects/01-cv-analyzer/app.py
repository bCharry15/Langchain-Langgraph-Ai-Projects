from dotenv import load_dotenv
import streamlit as st

from ui.streamlit_ui import main

# Carga variables locales desde .env sin incluirlas en el repositorio.
load_dotenv()

if __name__ == "__main__":
    main()
