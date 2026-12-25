# Contributor Setup Checker

A local browser workspace for checking common development tools before contributing to a project.

## Workspace preview

![Contributor Setup Checker browser workspace showing readiness and tool inventory](docs/workspace.png)

## Start

You need Python 3 to run the app. Open a terminal in this folder and run

```sh
python web_app.py
```

The browser opens automatically. If it does not, open the local address printed in the terminal. Press Ctrl+C to stop the app.

## Use the workspace

- Choose a Python, JavaScript, Java, Go, Rust or general project profile.
- Customize required tools with the checkboxes.
- Select **Run check** to refresh detected versions.
- Select **Copy report** to share the current results with a mentor.

The inventory checks Git, Python, Node.js, npm, Java, Go and Rust (rustc). Readiness counts only tools marked as required. A missing optional tool does not reduce the score. Profiles apply to the current page session.

## Terminal mode and tests

```sh
python setup_checker.py
python setup_checker.py --json
python -m unittest -v
```

On some systems use `python3` instead of `python`. The checker looks for commands on PATH, so a tool installed under a different command name may appear missing. Check your project's own setup instructions for required versions. The app does not install tools or change your system.
