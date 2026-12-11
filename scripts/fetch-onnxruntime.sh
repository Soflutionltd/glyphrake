#!/bin/sh
# Fetch the ONNX Runtime 1.31.1 libraries LiteParse expects, verify each archive against the
# sha256 pinned in crates/liteparse/src/models.rs, and place them in models/runtimes/<platform>/.
# The macOS arm64 library is also copied to models/ocria-nano/runtime/, LiteParse's default path.
set -eu
cd "$(dirname "$0")/.."
V=1.31.1
BASE="https://github.com/microsoft/onnxruntime/releases/download/v$V"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

fetch() { # platform archive sha256 member libname
  plat=$1 arch=$2 sum=$3 member=$4 lib=$5
  curl -fsSL "$BASE/$arch" -o "$TMP/$arch"
  got=$(shasum -a 256 "$TMP/$arch" | cut -d' ' -f1)
  [ "$got" = "$sum" ] || { echo "sha256 mismatch for $arch" >&2; exit 1; }
  mkdir -p "$TMP/x-$plat" "models/runtimes/$plat"
  case $arch in
    *.tgz) tar -xzf "$TMP/$arch" -C "$TMP/x-$plat" ;;
    *.zip) unzip -q "$TMP/$arch" -d "$TMP/x-$plat" ;;
  esac
  root=$(dirname "$(dirname "$member")")
  src=$(find "$TMP/x-$plat" -path "*$member" | head -1)
  cp "$src" "models/runtimes/$plat/$lib"
  for f in LICENSE ThirdPartyNotices.txt; do
    p=$(find "$TMP/x-$plat" -path "*$root/$f" | head -1)
    [ -n "$p" ] && cp "$p" "models/runtimes/$f"
  done
  echo "ok  $plat"
}

fetch osx-arm64     onnxruntime-osx-arm64-$V.tgz     2e1344a1926ee50eb25b38153cb6992c3567515aef0e677a1a520a1798896d6f onnxruntime-osx-arm64-$V/lib/libonnxruntime.$V.dylib  libonnxruntime.dylib
fetch linux-x64     onnxruntime-linux-x64-$V.tgz     c849e36a1ef3e22d4ff217b9d1ce4a3cf5b9467b975610913ae959ad5b16bdc9 onnxruntime-linux-x64-$V/lib/libonnxruntime.so.$V    libonnxruntime.so
fetch linux-aarch64 onnxruntime-linux-aarch64-$V.tgz 5317505e2da99be65f8e2775ba3c2afd6d2961fd78aba1bd8f56159f48820c78 onnxruntime-linux-aarch64-$V/lib/libonnxruntime.so.$V libonnxruntime.so
fetch win-x64       onnxruntime-win-x64-$V.zip       5869e26bb25314375f2d5ef1877e3ea06b1543d6c710e6e4a1ec2f7177ab4b2c onnxruntime-win-x64-$V/lib/onnxruntime.dll           onnxruntime.dll
fetch win-arm64     onnxruntime-win-arm64-$V.zip     817f4129073f84f81cde3ff92b1a4e06d007691e7208deed08a8b6d6df143f7f onnxruntime-win-arm64-$V/lib/onnxruntime.dll         onnxruntime.dll

mkdir -p models/ocria-nano/runtime
ln -sf ../../runtimes/osx-arm64/libonnxruntime.dylib models/ocria-nano/runtime/libonnxruntime.dylib
echo "done"
