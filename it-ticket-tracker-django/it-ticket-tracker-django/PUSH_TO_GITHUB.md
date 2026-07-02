# Push This Project to GitHub

Use this guide after creating the GitHub repository:

```text
https://github.com/KelvinKipchirchir/it-ticket-tracker-django
```

## Upload Through GitHub Website

1. Open the new repository.
2. Click **Add file**.
3. Click **Upload files**.
4. Open this local folder:

```text
it-ticket-tracker-django
```

5. Select everything inside the folder:

```text
README.md
manage.py
requirements.txt
.gitignore
PUSH_TO_GITHUB.md
config
tickets
```

6. Drag the selected files/folders into GitHub.
7. Scroll down and type this commit message:

```text
Initial commit - IT ticket tracker Django app
```

8. Click **Commit changes**.

## Push With Git Commands

Open Command Prompt or Git Bash inside this folder and run:

```bash
git init
git add .
git commit -m "Initial commit - IT ticket tracker Django app"
git branch -M main
git remote add origin https://github.com/KelvinKipchirchir/it-ticket-tracker-django.git
git push -u origin main
```
