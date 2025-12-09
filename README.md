# M5Stack AtomS3R Setup Guide

## Initial Setup

### Flash the Device with UiFlow AtomS3R Firmware
Flash the device with MicroPython firmware either from:
- [UIFlow2 website](https://uiflow2.m5stack.com/)
- AtomBurner software

## Required Files on Device

### `boot.py` (Required)
- **Purpose**: Runs automatically when the device boots (before `main.py`)
- **Use case**: Initialize system settings, configure hardware, set up network defaults
- **Execution order**: First file executed on boot
- **Example**: WiFi configuration, system parameters, hardware initialization

### `main.py` (Required)
- **Purpose**: Main application code that runs after `boot.py`
- **Use case**: Your application logic
- **Execution order**: Runs automatically after `boot.py` completes
- **Example**: Main program loop, user interactions, application features

## File Structure

```
/flash/
├── boot.py          # Runs first on boot (system initialization)
├── main.py          # Main application (runs after boot.py)
├── utils.py         # Utility functions (optional)
├── config.py        # Configuration settings (optional)
└── [other project files]  # Additional modules as needed
```

## Deployment

Each project folder (e.g., `ChatBot/`, `crypto_api/`) contains:
- `main.py` - Main application code
- Supporting modules (utils, config, etc.)
- `Makefile` - Deployment commands

Use the project-specific Makefile to deploy files to the device:
```bash
cd <project_folder>
make deploy
```

## Notes

- `boot.py` is executed first, then `main.py` runs automatically
- If `boot.py` doesn't exist, only `main.py` will run
- Files are stored in `/flash/` directory on the device
- Use `mpremote` commands to manage files on the device