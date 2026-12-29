# Publishing /run_multi on GitHub

These steps publish this folder as a GitHub repository named `run-multi`.

## Before you publish

1. Decide whether the repository will be **public** or **private**.
2. Choose a license if other people should be allowed to use or modify the
   code. MIT is a common permissive choice for a small tool like this. Without
   a license, other people generally do not have permission to reuse it.
3. Check that no secrets, personal paths, tokens, or private project details
   are in the files.
4. Run the validator:

   ```bash
   python3 tests/validate.py
   ```

5. Confirm the README clone URL points to
   `https://github.com/AidenQian08/run_multi.git`.

## Option 1: Publish with GitHub CLI

This is the fastest path if you have the GitHub CLI (`gh`) installed.

1. Install GitHub CLI if needed: https://cli.github.com/
2. Sign in:

   ```bash
   gh auth login
   ```

3. Open a terminal in this `run-multi` folder.
4. Initialize Git, commit, create the GitHub repository, and push:

   ```bash
   git init
   git add .
   git commit -m "Initial /run_multi Claude Code skill"
   gh repo create run-multi --public --source=. --remote=origin --push
   ```

   Use `--private` instead of `--public` if you do not want the repository to
   be public yet.

5. Open the repository page GitHub prints in the terminal.
6. Confirm the README renders correctly and the install instructions work from
   a fresh clone.

If `gh repo create` says the repository already exists, connect this folder to
that repository and push:

```bash
git remote add origin https://github.com/AidenQian08/run_multi.git
git branch -M main
git push -u origin main
```

## Option 2: Publish through the GitHub website

1. Go to https://github.com/new
2. Set **Repository name** to `run-multi`.
3. Add a short description, for example:
   `A six-agent Claude Code workflow: Maya, Alex, Paige, Bob, Selina, and Vera.`
4. Choose **Public** or **Private**.
5. Do not initialize with a README, `.gitignore`, or license if you plan to push
   this folder, because those files can create a merge conflict on first push.
   You can add a license afterward from the repository page.
6. Click **Create repository**.
7. In a terminal in this `run-multi` folder, run the commands GitHub shows, or:

   ```bash
   git init
   git add .
   git commit -m "Initial /run_multi Claude Code skill"
   git branch -M main
   git remote add origin https://github.com/AidenQian08/run_multi.git
   git push -u origin main
   ```

8. Refresh the GitHub repository page and confirm the README renders.

## After publishing

1. Test the public install path exactly as a new user would:

   ```bash
   git clone https://github.com/AidenQian08/run_multi.git
   cd run_multi
   ./install.sh
   claude
   ```

   Then run:

   ```text
   /run_multi --quick Say hello and name the team
   ```

2. Add repository topics on GitHub, such as `claude-code`, `ai-agents`,
   `subagents`, and `developer-tools`.
3. Add a license if you want others to reuse the project. On GitHub:
   **Add file → Create new file → name it `LICENSE` → Choose a license
   template**.
4. For future updates:

   ```bash
   git add .
   git commit -m "Describe the change"
   git push
   ```

5. Users update by pulling the repository and rerunning `./install.sh`.
