import os
import json
import shutil
import subprocess
import requests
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


def set_wallpaper(image_path):
    path = Path(image_path).resolve()
    if not path.is_file():
        raise FileNotFoundError(f"Wallpaper not found: {path}")

    abs_path = str(path)
    uri = path.as_uri()  # Properly encodes spaces, #, ?, etc.
    desktop = os.environ.get("XDG_CURRENT_DESKTOP", "").lower()

    if any(de in desktop for de in ("gnome", "ubuntu", "unity", "budgie")):
        subprocess.run(["gsettings", "set", "org.gnome.desktop.background", "picture-uri", uri], check=True)
        subprocess.run(["gsettings", "set", "org.gnome.desktop.background", "picture-uri-dark", uri], check=True)

    elif "kde" in desktop or "plasma" in desktop:
        if shutil.which("plasma-apply-wallpaperimage"):
            subprocess.run(["plasma-apply-wallpaperimage", abs_path], check=True)
        else:
            qdbus = shutil.which("qdbus6") or shutil.which("qdbus") or shutil.which("qdbus-qt5")
            if not qdbus:
                raise RuntimeError("Neither plasma-apply-wallpaperimage nor qdbus found.")
            safe_uri = json.dumps(uri)  # Safely escapes quotes for JS
            script = f"""
                var allDesktops = desktops();
                for (var i = 0; i < allDesktops.length; i++) {{
                    var d = allDesktops[i];
                    d.wallpaperPlugin = "org.kde.image";
                    d.currentConfigGroup = Array("Wallpaper", "org.kde.image", "General");
                    d.writeConfig("Image", {safe_uri});
                }}
                """
            subprocess.run([qdbus, "org.kde.plasmashell", "/PlasmaShell", "org.kde.PlasmaShell.evaluateScript", script],
                           check=True)

    elif "xfce" in desktop:
        # Dynamically finds all connected monitors/workspaces
        props = subprocess.check_output(["xfconf-query", "-c", "xfce4-desktop", "-l"], text=True).splitlines()
        for prop in props:
            if prop.endswith("/last-image"):
                subprocess.run(["xfconf-query", "-c", "xfce4-desktop", "-p", prop, "-s", abs_path], check=True)

    elif "cinnamon" in desktop:
        subprocess.run(["gsettings", "set", "org.cinnamon.desktop.background", "picture-uri", uri], check=True)

    elif "mate" in desktop:
        subprocess.run(["gsettings", "set", "org.mate.background", "picture-filename", abs_path], check=True)

    elif os.environ.get("WAYLAND_DISPLAY"):
        if shutil.which("swww"):
            subprocess.run(["swww", "img", abs_path], check=True)
        elif shutil.which("swaybg"):
            subprocess.Popen(["swaybg", "-i", abs_path, "-m", "fill"])
        else:
            raise RuntimeError("No supported Wayland wallpaper utility found (install swww or swaybg).")

    else:
        if shutil.which("feh"):
            subprocess.run(["feh", "--bg-fill", abs_path], check=True)
        elif shutil.which("nitrogen"):
            subprocess.run(["nitrogen", "--set-zoom-fill", abs_path, "--save"], check=True)
        else:
            raise RuntimeError("No supported X11 wallpaper utility found (install feh or nitrogen).")


def main():
    #download_path = Path.home() / "reepmage" / "Bing_images" #custom download path for general users

    download_path = Path.home() / "PycharmProjects" / "reepmage" / "Bing_images" # my custom download path
    #cleanup_images(download_path) #deletes all the files and then download another one

    saved_file = download_image(download_path)
    set_wallpaper(saved_file)




if __name__ == "__main__":
    main()