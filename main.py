import os
import subprocess
import requests


def download_image(download_path):
    os.makedirs(download_path, exist_ok=True)

    api_url = "https://www.bing.com/HPImageArchive.aspx?format=js&idx=0&n=1"
    response = requests.get(api_url, timeout=10)
    response.raise_for_status()
    data = response.json()

    image_info = data["images"][0]
    url_base = image_info["urlbase"]  # e.g., /th?id=OHR.SommaroyBridge_EN-US6643887924

    # Try UHD first, fallback to 1920x1080 if UHD isn't available
    for resolution in ("_UHD.jpg", "_1920x1080.jpg"):
        image_url = f"https://www.bing.com{url_base}{resolution}"
        img_response = requests.get(image_url, timeout=15)
        if img_response.status_code == 200:
            filename = f"{url_base.split('id=')[1]}{resolution}"
            file_path = os.path.join(download_path, filename)
            with open(file_path, "wb") as f:
                f.write(img_response.content)
            return file_path

    return None


def set_wallpaper(file_path):
    if not file_path or not os.path.isfile(file_path):
        print("No valid wallpaper file found.")
        return

    uri = f"file://{os.path.abspath(file_path)}"
    for key in ("picture-uri", "picture-uri-dark"):
        subprocess.run(
            ["gsettings", "set", "org.gnome.desktop.background", key, uri],
            check=True,
        )


def main():
    download_path = "/home/matei/PycharmProjects/reepmage/Bing_images"
    saved_file = download_image(download_path)
    set_wallpaper(saved_file)


if __name__ == "__main__":
    main()
