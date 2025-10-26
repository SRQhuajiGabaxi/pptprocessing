import os

ROOT_DIR = "./ppt_xml"

KEYWORDS = ["kimi"]

for root, dirs, files in os.walk(ROOT_DIR):
    for file in files:
        if file.endswith(".xml") or file.endswith(".xml.rels"):
            file_path = os.path.join(root, file)
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    for lineno, line in enumerate(f, start=1):
                        for kw in KEYWORDS:
                            if kw in line:
                                print(f"[MATCH] {file_path} (line {lineno}): {kw}")
            except UnicodeDecodeError:
                print(f"[SKIP] Cannot decode {file_path}")
