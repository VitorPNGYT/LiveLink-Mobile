"""LiveLink Mobile application entry point."""

try:
    from ui.dashboard import run_app
except ModuleNotFoundError as error:
    if error.name and error.name.startswith("kivy"):
        raise SystemExit(
            "Kivy is required to launch the dashboard. Install dependencies with: "
            "python -m pip install -r requirements.txt"
        ) from error
    raise


if __name__ == "__main__":
    run_app()
