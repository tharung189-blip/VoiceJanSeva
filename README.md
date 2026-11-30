# VoiceJanSeva
Voice-first civic complaint drafting for Bharat. Independent prototype; no official government integration.

## Run
Open index.html in a browser, or serve with `python -m http.server 8000` and visit http://localhost:8000.
Docker: `docker build -t voice-janseva .` then `docker run --rm -p 8000:8000 voice-janseva`.

## Features
English/Hindi/Kannada browser speech recognition where supported; Wispr Flow can dictate into the text box as an external input tool. Manual entry and sample fallback, keyword-based editable category and priority, local evidence preview, draft download, local history. No secret keys or paid APIs. Browser speech recognition may use the browser vendor's online service; microphone permissions and HTTPS or localhost may be required. Evidence is not uploaded or persisted. Draft text stays in browser storage unless downloaded or shared. No translation or automatic official submission. The Dockerfile is standalone, not verified against the organizer's specific template.

## Deploy
Upload files to a public GitHub repository. Enable GitHub Pages from main / root in Settings > Pages. Test the deployed URL and microphone. Use synthetic data for public demos.

## Optional Python backend
Run `python app.py` and open http://localhost:8000. No dependencies required. The POST `/api/classify` endpoint classifies complaint text and suggests priority. The UI uses the API when available, otherwise uses equivalent browser logic. GitHub Pages hosts only the frontend fallback; Docker runs the actual backend on port 8000 (use `docker run --rm -p 8000:8000 voice-janseva`). Do not submit real personal details; the backend receives complaint text for classification but does not persist it. Browser history remains local.
