FILE=$(ls *.pptx 2>/dev/null | head -n 1)

if [ -z "$FILE" ]; then
  echo "ppt not find"
  exit 1
fi
OUT_DIR="ppt_xml"

cp "$FILE" temp.zip
unzip -q temp.zip -d "$OUT_DIR"
rm temp.zip