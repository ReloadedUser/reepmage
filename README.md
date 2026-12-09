# reepmage

`reepmage` is a Python script that downloads Bing's daily image and applies it as your desktop wallpaper.

## Features

- Downloads Bing's current image, preferring UHD and falling back to 1920×1080.
- Checks for a new wallpaper every 10 minutes while the script is running.
- Avoids repeatedly downloading or changing the wallpaper when it is already the latest image.

## Supported operating systems and desktops

The current code supports **Linux desktop sessions only**. 

| Linux desktop/session | Required command |
|---|---|
| GNOME, Ubuntu, Unity, Budgie | `gsettings` |
| KDE Plasma | `plasma-apply-wallpaperimage` |
| XFCE | `xfconf-query` |
| Cinnamon | `gsettings` |
| MATE | `gsettings` |
| Wayland session not matched above | `swww` or `swaybg` |
| X11 session not matched above | `feh` or `nitrogen` |


**Windows and macOS are not supported** by the current wallpaper-setting code.

## Requirements

- Python 3
- requirements.txt

## Download and setup

1. Clone the repository and enter its folder:

   ```bash
   git clone https://github.com/ReloadedUser/reepmage.git
   cd reepmage
   ```

2. Change the variable `

3. Install the Python dependency:

   ```bash
   python3 -m pip install -r requirements.txt
   ```

4. Run the script:

   ```bash
   python3 main.py
   ```


## Does it start automatically at startup?

**Yes, on supported Linux desktop sessions.** Running `main.py` creates the autostart entry if it does not already exist. At the next login, reepmage starts automatically and remains active so it can check for a new Bing wallpaper every 10 minutes.

The script waits 5 seconds when it starts, before its first wallpaper update, to give the desktop environment time to finish loading. It sets the latest available image on startup and only applies a replacement later when a new Bing image is available.

To stop reepmage, stop the running `main.py` process. To disable Linux autostart, remove:

```text
~/.config/autostart/reepmage.desktop
```
