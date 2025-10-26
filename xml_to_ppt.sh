ORIGINAL=$(ls *.pptx 2>/dev/null | head -n 1)
if [ -z "$ORIGINAL" ]; then
  echo "ppt not find"
  exit 1
fi

BASENAME="${ORIGINAL%.pptx}"
OUT_FILE="${BASENAME}_new.pptx"

SRC_DIR="ppt_xml"

cd "$SRC_DIR"

zip -qr "../temp.zip" ./*

cd ..
mv temp.zip "$OUT_FILE"