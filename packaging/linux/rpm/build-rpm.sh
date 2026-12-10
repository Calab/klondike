#!/usr/bin/env bash
# Build an .rpm around dist/csd-klondike (run PyInstaller first).
# Result: packaging/linux/rpm/build/RPMS/x86_64/*.rpm
set -e
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"
cd "$HERE"
VERSION="$(python3 ../../version.py)"
python3 ../../version.py check

rm -rf build
mkdir -p build/SOURCES
cp "$ROOT/dist/csd-klondike" ../ca.csd.klondike.desktop ../ca.csd.klondike.metainfo.xml \
   ../icons/ca.csd.klondike.png "$ROOT/LICENSE" build/SOURCES/

rpmbuild -bb csd-klondike.spec \
  --define "_topdir $HERE/build" \
  --define "_sourcedir $HERE/build/SOURCES" \
  --define "_version $VERSION"

echo "Built: $(ls "$HERE"/build/RPMS/*/*.rpm)"
