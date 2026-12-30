#!/bin/sh
set -eu
dir=$1
mkdir -p "$dir"
# Renderer accepts times in sixtieths of a second. Existing frames in the output folder are skipped.
sh w1/run.sh "$dir" 720 0:480 2
