set -eu
cd "$(dirname "$0")/.."
export EGL_PLATFORM=surfaceless LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=2 XDG_CACHE_HOME=/tmp/wcache NODE_PATH=${LIB:-/tmp/w1}/node_modules
"$NODE_PATH/.bin/esbuild" rau/phim.js --bundle --outfile=/tmp/rau.js --log-level=error
node rau/dung.cjs "$@"
