# Android development notes

## Current prototype

The dashboard uses Kivy and is designed to be tested on Android through a Python environment that supports Kivy, or on desktop Python for early UI checks.

Install the current UI dependency with:

```bash
python -m pip install -r requirements.txt
```

Run:

```bash
python main.py
```

## Android limitations and future work

- A normal Kivy screen is not the same as a system-wide floating overlay.
- Drawing over another app requires Android overlay permission and native Android integration.
- Reliable background execution requires an Android foreground service, a persistent notification, and lifecycle handling.
- Battery restrictions and Android versions affect background behavior.
- Platform chat connectors must use supported APIs and secure credential handling.
- Game actions require a specific supported integration. The app cannot assume it can control arbitrary Play Store games.

These native capabilities are intentionally not represented as working features in 0.1.0-dev. They need separate implementation and device testing before being advertised as available.
