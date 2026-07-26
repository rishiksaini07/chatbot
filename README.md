# Laptop Info Chatbot

A simple rule-based chatbot (Streamlit web app) that answers questions about
laptop GPUs, CPUs, RAM, storage, gaming performance, price, and brands —
and gives a combined verdict if you tell it both your GPU and CPU
(e.g. "I have RTX40 and Ryzen7").

## Files
- `app.py` — the Streamlit app
- `requirements.txt` — Python dependencies
- `.gitignore`

## 1. Run it locally

```bash
# 1. (Optional but recommended) create a virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

Streamlit will print a local URL, usually:
```
Local URL: http://localhost:8501
```
Open that in your browser — the chatbot UI will load there.

## 2. Push it to GitHub

From inside this project folder:

```bash
git init
git add .
git commit -m "Laptop info chatbot - Streamlit app"

# Create an empty repo on GitHub first (via github.com/new), then:
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo-name>.git
git push -u origin main
```

Replace `<your-username>` and `<your-repo-name>` with your GitHub username and
the repo name you created.

## 3. Deploy on Streamlit Community Cloud

1. Go to https://share.streamlit.io/deploy
2. Sign in with your GitHub account (if not already).
3. Pick the repository you just pushed, the `main` branch, and set the
   main file path to `app.py`.
4. Click **Deploy**.

Streamlit Cloud will install `requirements.txt` automatically and give you a
public URL like:
```
https://<your-app-name>.streamlit.app
```

Any time you `git push` new changes to the `main` branch, the deployed app
will automatically redeploy with the update.
