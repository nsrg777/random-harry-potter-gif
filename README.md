# gif

Simple script to combine images into an animated GIF using Pillow.

Usage

```powershell
python -m pip install --user -r requirements.txt
python gif.py --duration-ms 800 --output team.gif
```

Files

- `gif.py` — main script
- `requirements.txt` — Python dependencies

To publish this repo to GitHub run:

```powershell
# create remote and push (requires `gh` CLI authenticated):
gh repo create <your-username>/gif --public --source=. --remote=origin --push --confirm

# or manually:
git remote add origin git@github.com:<your-username>/gif.git
git push -u origin main
```
