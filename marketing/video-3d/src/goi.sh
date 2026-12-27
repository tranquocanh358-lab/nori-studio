#!/bin/sh
# sh goi.sh <dự án> <thư mục có node_modules: three@0.170 @dimforge/rapier3d-compat esbuild>
cd "$(dirname "$0")" && NODE_PATH=$2/node_modules "$2/node_modules/.bin/esbuild" "du-an/$1.js" --bundle --minify --outfile=goi.js --log-level=error
