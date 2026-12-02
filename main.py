import os
import subprocess
import requests
import ctypes
from pathlib import Path

# Updates and _toDo:
# automatically delete older photos


def most_recent_file(download_path):
    most_recent = None
    most_recent_time = 0

    for entry in os.scandir(download_path):
        if entry.is_file():
            mod_time = entry.stat().st_mtime_ns
            if mod_time > most_recent_time:
                most_recent = entry.name
                most_recent_time = mod_time

    return most_recent


def cleanup_images(download_path):
    for entry in os.scandir(download_path):
        os.remove(entry.path)
    saved_file=download_image(download_path)
    set_wallpaper(saved_file)



def download_image(download_path):
    os.makedirs(download_path, exist_ok=True)

    api_url = "https://www.bing.com/HPImageArchive.aspx?format=js&idx=0&n=1"
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()

    data = response.json()
    image_info = data["images"][0]
    url_base = image_info["urlbase"]

    for resolution in ("_UHD.jpg", "_1920x1080.jpg"):
        image_url = f"https://www.bing.com{url_base}{resolution}"
        img_response = requests.get(image_url, timeout=15)

        if img_response.status_code == 200:
            filename = f"{url_base.split('id=')[1]}{resolution}"
            file_path = os.path.join(download_path, filename)

            newest_file=most_recent_file(download_path) # checks if the file was already downloaded
            if newest_file == filename: # button for more security-always download new file
                exit(0)

            with open(file_path, "wb") as f:
                f.write(img_response.content)
            return file_path


def set_wallpaper(file_path):
    if not file_path or not os.path.isfile(file_path):
        raise FileNotFoundError ("No valid wallpaper file found.")

    desktop = os.environ.get("XDG_CURRENT_DESKTOP", "").lower()
    session = os.environ.get("DESKTOP_SESSION", "").lower()
    combined = f"{desktop}:{session}"


    if os.name == "nt":
        abs_path_win = os.path.abspath(file_path)
        SPI_SETDESKWALLPAPER = 20
        SPIF_UPDATEINIFILE = 0x01
        SPIF_SENDWININICHANGE = 0x02
        ctypes.windll.user32.SystemParametersInfoW(SPI_SETDESKWALLPAPER, 0, abs_path_win,SPIF_UPDATEINIFILE | SPIF_SENDWININICHANGE)


    elif "kde" in combined or "plasma" in combined:
        abs_path = str(Path(file_path).expanduser().resolve())
        subprocess.run(["plasma-apply-wallpaperimage", abs_path], check=True)
    elif "gnome" in combined:
        image_path = f"file://{os.path.abspath(file_path)}"
        for key in ("picture-uri", "picture-uri-dark"):
            subprocess.run(
                ["gsettings", "set", "org.gnome.desktop.background", key, image_path],
                check=True,
            )
    else:
        raise OSError ("It looks like you aren't using GNOME or KDE on Linux. This program doesn't support other desktop environments.")


def main():
    download_path = Path.home() / "PycharmProjects" / "reepmage" / "Bing_images" # configure this for you own dowloads folder
    #cleanup_images(download_path) #deletes all the files and then download another one

    saved_file = download_image(download_path)
    set_wallpaper(saved_file)




if __name__ == "__main__":
    main()