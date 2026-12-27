#!/bin/sh
# sh hang.sh <lệnh...>: xếp hàng xem thử, mỗi lúc chỉ một lệnh chạy để khỏi quá tải máy
exec flock /tmp/claude-0/s/851725501600/scratchpad/xem.khoa "$@"
