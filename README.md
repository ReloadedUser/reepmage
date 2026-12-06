# reepmage

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/) [![GitHub stars](https://img.shields.io/github/stars/ReloadedUser/reepmage?style=flat)](https://github.com/ReloadedUser/reepmage/stargazers) [![GitHub last commit](https://img.shields.io/github/last-commit/ReloadedUser/reepmage?style=flat)](https://github.com/ReloadedUser/reepmage/commits/master) [![License](https://img.shields.io/badge/license-Unlicensed-lightgrey)](https://github.com/ReloadedUser/reepmage)


A Python script that downloads the daily Bing wallpaper and sets it as your desktop wallpaper.

## Features

- Downloads the current Bing daily image.
- Prefers the UHD (`_UHD.jpg`) image and falls back to `1920x1080`.
- Avoids reapplying the newest image when it has already been downloaded.
- Supports Windows and multiple Linux desktop environments.
- Includes a cleanup mode that replaces all existing images with a new Bing wallpaper.
- Writes runtime messages to `reepmage_log.log`.

## Supported platforms

| Platform | Desktop / mechanism | Supported |
|---|---|---|
| Windows | `SystemParametersInfoW` | Planned, but not implemented in the current Linux-focused code |
| GNOME, Ubuntu, Unity, Budgie | `gsettings` | Supported |
| KDE / Plasma | `plasma-apply-wallpaperimage`, or `qdbus6` / `qdbus` / `qdbus-qt5` fallback | Supported |
| XFCE | `xfconf-query` | Supported |
| Cinnamon | `gsettings` | Supported |
| MATE | `gsettings` | Supported |
| Wayland compositors | `awww` or `swaybg` | Supported |
| X11 desktops | `feh` or `nitrogen` | Supported |
| macOS | — | Not supported |

Desktop detection uses `XDG_CURRENT_DESKTOP`. Wayland is detected with `WAYLAND_DISPLAY`, while X11 fallback tools are used when no desktop-specific mechanism is matched.

## Requirements

- Python 3
- `requests >= 2.34.2`
- Internet access
- One of the supported desktop environments or wallpaper utilities

### Linux wallpaper tools

Install at least one appropriate tool for your desktop:

- GNOME, Ubuntu, Unity, Budgie, Cinnamon, or MATE: `gsettings`
- KDE / Plasma: `plasma-apply-wallpaperimage` or `qdbus`
- XFCE: `xfconf-query`
- Wayland: `awww` or `swaybg`
- X11: `feh` or `nitrogen`

## Installation

Clone the repository and install the dependency:

```bash
git clone https://github.com/ReloadedUser/reepmage.git
cd reepmage
python -m pip install -r requirements.txt
```

On Linux, you may need to use `python3` and `pip3`:

```bash
python3 -m pip install -r requirements.txt
```

## Configuration

The default download path is hard-coded in `main.py`:

```python
download_path = Path.home() / "PycharmProjects" / "reepmage" / "Bing_images"
```

Change it to your preferred directory, for example:

```python
download_path = Path.home() / "Pictures" / "reepmage"
```

The script creates the directory automatically.

## Usage

Run the script from the repository directory:

```bash
python main.py
```

Or on Linux:

```bash
python3 main.py
```

The script:

1. Requests the latest Bing image metadata.
2. Tries the UHD resolution, then `1920x1080`.
3. Saves the image in the configured directory.
4. Sets the downloaded image as the desktop wallpaper.

If the newest file already has the selected wallpaper filename, the script exits before downloading or applying it again.

## Cleanup mode

`cleanup_images(download_path)` deletes the files in the download directory, downloads the latest Bing wallpaper, and applies it.

To enable cleanup mode, uncomment this line in `main()`:

```python
cleanup_images(download_path)
```

The cleanup function removes all entries in the folder, so use it only with a dedicated image directory.

## Desktop environment behavior

- GNOME/Ubuntu/Unity/Budgie set both `picture-uri` and `picture-uri-dark`.
- KDE/Plasma first tries `plasma-apply-wallpaperimage`, then falls back to a `qdbus` script.
- XFCE updates each XFCE desktop property ending in `/last-image`.
- Cinnamon, MATE, Wayland, and X11 use their respective supported commands.
- Unsupported environments raise a clear `RuntimeError` or `OSError` instead of silently failing.

## How it works

- `download_image(download_path)` requests Bing metadata and downloads the first available supported resolution.
- `most_recent_file(download_path)` identifies the newest file in the image directory.
- `cleanup_images(download_path)` clears the directory, downloads a replacement, and sets it as the wallpaper.
- `set_wallpaper(image_path)` detects the current desktop and invokes the matching wallpaper mechanism.
- `main()` configures the download path and starts the download and wallpaper-setting process.

## Logging

Runtime messages are appended to `reepmage_log.log` in the directory where the script is run. Logging includes:

- Successful wallpaper changes
- Missing wallpaper files
- Missing desktop utilities

## Notes

- The script does not schedule automatic wallpaper changes; run it manually or use your operating system's task scheduler.
- Metadata requests time out after 10 seconds; image downloads time out after 15 seconds.
- The script exits with status code `0` when the newest file already matches the selected Bing wallpaper.
- Windows support is not currently implemented in `set_wallpaper()` even though it was planned in earlier documentation.

## Project structure

```text
reepmage/
├── main.py           # Image download and wallpaper implementation
└── requirements.txt  # Python dependency
```

## Dependency

- [`requests`](https://pypi.org/project/requests/) — HTTP requests for the Bing API and image downloads

### README made by Copilot.
