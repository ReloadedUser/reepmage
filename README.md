# reepmage

`reepmage` is a Python script that downloads the current Bing daily image and applies it as your desktop wallpaper.

## Features

- Downloads Bing's current image, preferring UHD and falling back to 1920×1080.
- Applies the wallpaper using the available Linux desktop tools.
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

On its first run, reepmage creates an autostart entry at `~/.config/autostart/reepmage.desktop` (or under `$XDG_CONFIG_HOME` if that variable is set). The entry points to the script and the Python interpreter used to run it. You can also launch it again manually with `python3 main.py`.

## Does it start automatically at startup?

**Yes, on supported Linux desktop sessions.** Running `main.py` creates the autostart entry if it does not already exist. At the next login, your desktop environment launches reepmage; it waits briefly for the desktop to load, then downloads and applies the current Bing wallpaper.

This is a **login startup**, not a daily timer. To refresh the wallpaper every day, the script must run again (for example, by logging in daily or configuring a scheduler yourself). The project does not currently configure a daily schedule. Windows and macOS autostart are not implemented.

To disable Linux autostart, remove:

```text
~/.config/autostart/reepmage.desktop
```

If you use a custom `$XDG_CONFIG_HOME`, remove `autostart/reepmage.desktop` from that configuration directory instead.

## Download and log locations

The current script uses these paths under your home directory:

- Wallpapers: `~/PycharmProjects/reepmage/Bing_images/`
- Log: `~/PycharmProjects/reepmage/reepmage_log.log`

The folders are created as needed. If you want different locations, edit `download_path` and `log_path` in `main.py` before running the script. Keep the script at a stable location after enabling autostart, because the autostart entry stores its current absolute path.

## Troubleshooting

- If wallpaper setting fails, check that the required desktop utility is installed and available on `PATH`.
- Check `~/PycharmProjects/reepmage/reepmage_log.log` for error details (or the location configured in `main.py`).
- The script needs internet access to retrieve Bing's image metadata and download the image.
