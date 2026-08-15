"""
widgets/ klasörünü tarar, her alt klasördeki widget.json'ı okur
ve Widget nesneleri oluşturur.
"""

import os
import json
from core.widget_base import Widget

WIDGETS_DIR = "widgets"


def scan_widgets() -> list:
    """widgets/ klasörünün altındaki her alt klasörü tarar."""
    widget_list = []

    if not os.path.isdir(WIDGETS_DIR):
        return widget_list

    for folder_name in sorted(os.listdir(WIDGETS_DIR)):
        folder_path = os.path.join(WIDGETS_DIR, folder_name)
        if not os.path.isdir(folder_path):
            continue

        manifest = _load_manifest(folder_path)
        if manifest:
            widget_list.append(Widget(manifest, folder_path))

    return widget_list


def _load_manifest(folder_path: str):
    manifest_path = os.path.join(folder_path, "widget.json")

    if os.path.exists(manifest_path):
        with open(manifest_path, "r", encoding="utf-8") as f:
            return json.load(f)

    # TODO (ekip): widget.json yoksa ve klasörde tek bir resim
    # dosyası varsa, otomatik olarak varsayılan değerlerle bir
    # "image" manifesti oluşturun. Bu, projenin 6. maddesindeki
    # "sadece resmi koymak yeterli olsun" hedefini tamamlıyor.
    return None
