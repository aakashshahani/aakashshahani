"""Strip the radar chart, language pie and star/fork counts from the 3D graphs,
leaving the calendar, the contribution total and the date range."""
import glob
import xml.etree.ElementTree as ET

ET.register_namespace("", "http://www.w3.org/2000/svg")


def text_of(el):
    return " ".join((t.text or "").strip() for t in el.iter() if t.tag.endswith("text"))


def keep_in_summary(el):
    if not el.tag.endswith("text"):
        return False  # star and fork icons
    words = (el.text or "").strip()
    return el.get("class") == "fill-strong" or words == "contributions" or "/" in words


for path in glob.glob("profile-3d-contrib/*.svg"):
    tree = ET.parse(path)
    root = tree.getroot()
    for child in list(root):
        words = text_of(child)
        if "Commit" in words or "Python" in words:
            root.remove(child)
        elif "contributions" in words:
            for el in list(child):
                if not keep_in_summary(el):
                    child.remove(el)
    tree.write(path, encoding="unicode")
