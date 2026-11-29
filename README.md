# PDF Lock & Unlock (Web)

Flask and Streamlit web interface for encrypting PDFs with password protection and decrypting protected PDFs using `pypdf`.

## Version Ecosystem
- **Web Version (this repo)**: `pdf-lock-unlock/web`
- **CLI Version**: `pdf-lock-unlock-cli` (`pdf-lock-unlock/cli`)

## Run Locally
### Flask Web App
```bash
pip install -r backend/requirements.txt
flask --app backend/app run --host 0.0.0.0 --port 5050
```
### Streamlit App
```bash
streamlit run streamlit_version.py
```
