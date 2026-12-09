# reepmage

`reepmage` is a Python script that downloads Bing's daily image and applies it as your desktop wallpaper.

## Features

- Downloads Bing's current image, preferring UHD and falling back to 1920×1080.
- Applies the wallpaper using the available Linux desktop tools.
- Checks for a new wallpaper every 10 minutes while the script is running.
- Avoids repeatedly downloading or changing the wallpaper when it is already the latest image.
- Creates a Linux desktop-session autostart entry the first time it runs.
- Writes runtime messages to a log file.

## Supported operating systems and desktops

The current code supports **Linux desktop sessions only**. It detects the desktop from `XDG_CURRENT_DESKTOP` and uses the corresponding wallpaper utility:

| Linux desktop/session | Required command |
|---|---|
| GNOME, Ubuntu, Unity, Budgie | `gsettings` |
| KDE Plasma | `plasma-apply-wallpaperimage` |
| XFCE | `xfconf-query` |
| Cinnamon | `gsettings` |
| MATE | `gsettings` |
| Wayland session not matched above | `swww` or `swaybg` |
| X11 session not matched above | `feh` or `nitrogen` |

Install the utility appropriate for your desktop if it is not already available. KDE currently requires `plasma-apply-wallpaperimage`.

**Windows and macOS are not supported** by the current wallpaper-setting code.

## Requirements

- Python 3
- Internet connection
- The appropriate Linux wallpaper command listed above

## Download and setup

1. Clone the repository and enter its folder:

   ```bash
   git clone https://github.com/ReloadedUser/reepmage.git
   cd reepmage
   ```

2. Install the Python dependency:

   ```bash
   python3 -m pip install -r requirements.txt
   ```

3. Run the script:

   ```bash
   python3 main.py
   ```

Keep the terminal process running. The script waits 5 seconds after startup, sets the latest available wallpaper, and then checks Bing every 10 minutes.

On its first run, reepmage creates an autostart entry at `~/.config/autostart/reepmage.desktop` (or under `$XDG_CONFIG_HOME` if that variable is set). The entry points to the script and the Python interpreter used to create it.

## Does it start automatically at startup?

**Yes, on supported Linux desktop sessions.** Running `main.py` creates the autostart entry if it does not already exist. At the next login, reepmage starts automatically and remains active so it can check for a new Bing wallpaper every 10 minutes.

The script waits 5 seconds when it starts, before its first wallpaper update, to give the desktop environment time to finish loading. It sets the latest available image on startup and only applies a replacement later when a new Bing image is available.

To stop reepmage, stop the running `main.py` process. To disable Linux autostart, remove:

```text
~/.config/autostart/reepmage.desktop
```

If you use a custom `$XDG_CONFIG_HOME`, remove `autostart/reepmage.desktop` from that configuration directory instead.

## Download and log locations

The current script uses these paths under your home directory:

- Wallpapers: `~/PycharmProjects/reepmage/Bing_images/`
- Log: `~/PycharmProjects/reepmage/reepmage_log.log`

The folders are created as needed. If you want different locations, edit `download_path` and `log_path` in `main.py` before running the script. Keep the script at a stable location after enabling autostart because the desktop entry stores the resolved script path.

## Troubleshooting

- If wallpaper setting fails, check that the required desktop utility is installed and available on `PATH`.
- Check `~/PycharmProjects/reepmage/reepmage_log.log` for error details (or the location configured in `main.py`).
- The script needs internet access to retrieve Bing's image metadata and download the image.
- If reepmage is no longer updating, make sure `main.py` is still running. The 10-minute check loop is active only while the process is running.
