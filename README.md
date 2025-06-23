# Battery Status Checker

This CLI tool checks your battery status, charging status, and warns when battery is low.

## Features
- Displays battery percentage
- Shows if device is plugged in or running on battery
- Warns if battery is below 20% and not charging

## How to Run

1. Run the setup script:
    ```
    setup_env.bat
    ```

2. Activate the virtual environment:
    ```
    venv\Scripts\activate
    ```

3. Run the script:
    ```
    python main.py
    ```

## Example Output

```
=== Battery Status Checker ===

Battery Percentage : 15%
Power Status : On Battery
```