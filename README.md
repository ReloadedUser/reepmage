# reepmage

Python script that downloads the daily Bing wallpaper and sets it as the desktop wallpaper.

## Features

- Fetches the current Bing daily image.
- Downloads the UHD image when available, with a `1920x1080` fallback.
- Supports Windows, Ubuntu/KDE (Plasma), and Ubuntu/GNOME.
- Skips the download if the newest image in the output folder is already the selected wallpaper.
- Includes a cleanup function that deletes existing images before downloading a replacement.

## Supported operating systems and desktop environments

| Platform | Desktop environment / mechanism | Support |
|---|---|---|
| Windows | `SystemParametersInfoW` | Supported |
| Linux | KDE Plasma via `plasma-apply-wallpaperimage` | Supported |
| Linux | GNOME via `gsettings` | Supported |
| Linux | Other desktop environments | Not supported |
| macOS | — | Not supported |

The Linux desktop detection uses `XDG_CURRENT_DESKTOP` and `DESKTOP_SESSION`. One of those values must contain `kde`, `plasma`, or `gnome`.

## Requirements

- Python 3
- `requests`
- Internet access
- A supported operating system and desktop environment
- KDE: the `plasma-apply-wallpaperimage` command
- GNOME: the `gsettings` command

## Installation

Clone the repository and install the dependency:

```bash
git clone https://github.com/ReloadedUser/reepmage.git
cd reepmage
python -m pip install -r requirements.txt
```

On Linux, you may need to use `python3` and `pip3` instead:

```bash
python3 -m pip install -r requirements.txt
```

## Configuration

The download directory is configured in `main.py`:

```python
download_path = Path.home() / "PycharmProjects" / "reepmage" / "Bing_images"
```

Change this path to any directory where you want wallpaper images saved. For example:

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
2. Downloads the UHD version when available, otherwise the `1920x1080` version.
3. Saves the image in the configured `Bing_images` directory.
4. Sets the downloaded image as the desktop wallpaper.

### Optional cleanup mode

`cleanup_images(download_path)` removes all files in the download directory, downloads a new image, and sets it as the wallpaper.

To enable it, uncomment this line in `main()`:

```python
cleanup_images(download_path)
```

The normal download line will remain active, so on repeated runs the script will usually exit before the new file is applied if the same wallpaper has already been downloaded.

## How it works

- `download_image(download_path)` calls the Bing Image Archive API and tries `_UHD.jpg` before `_1920x1080.jpg`.
- `most_recent_file(download_path)` checks the most recently modified file in the image directory.
- `cleanup_images(download_path)` clears the image directory before downloading a replacement.
- `set_wallpaper(file_path)` detects the operating system and desktop environment, then uses the appropriate wallpaper command or Windows API.
- `main()` configures the download path and starts the download and wallpaper-setting process.

## Notes

- The script does not currently schedule automatic wallpaper changes; run it manually or add it to a task scheduler.
- The request timeout is 10 seconds for metadata and 15 seconds for the image download.
- The script exits with status code `0` when the newest file in the folder is already the selected Bing wallpaper.
- Unsupported Linux desktop environments raise an `OSError` with instructions for supported environments.

## Project structure

```text
reepmage/
├── main.py           # Image download and wallpaper-setting implementation
└── requirements.txt  # Python dependency
```

## Dependency

- [`requests`](https://pypi.org/project/requests/) — HTTP requests for the Bing API and image download
