#!/usr/bin/env bash
set -eu
cp -R "$(dirname "$0")/files/." .
# Written here, not kept in files/, so it doesn't hide the fixture's .grill/ in this repo.
echo ".grill/" > .gitignore
git init -q .
