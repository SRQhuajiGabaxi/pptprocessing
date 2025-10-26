import os
import xml.etree.ElementTree as ET

ROOT_DIR = "./ppt_xml"

total_files = 0
total_attrs_removed = 0

for root, dirs, files in os.walk(ROOT_DIR):
    for file in files:
        if file.endswith(".xml"):
            file_path = os.path.join(root, file)
            try:
                tree = ET.parse(file_path)
                root_elem = tree.getroot()

                attrs_removed = 0

                for elem in root_elem.iter():
                    if "descr" in elem.attrib:
                        del elem.attrib["descr"]
                        attrs_removed += 1

                if attrs_removed > 0:
                    tree.write(file_path, encoding="utf-8", xml_declaration=True)
                    total_files += 1
                    total_attrs_removed += attrs_removed
                    print(f"[CLEANED] {file_path}  ({attrs_removed} descr removed)")

            except ET.ParseError:
                print(f"[SKIP] Parse error in {file_path}")
            except UnicodeDecodeError:
                print(f"[SKIP] Encoding error in {file_path}")
