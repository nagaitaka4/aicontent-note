#!/bin/bash
# js.sh jsファイル 引数1 引数2 引数3
osascript - "$1" "$2" "$3" "$4" <<'A'
on run a
set js to read (POSIX file (item 1 of a)) as «class utf8»
with timeout of 100 seconds
tell application "/Applications/Adobe Photoshop 2027/Adobe Photoshop 2027.app"
return do javascript js with arguments {item 2 of a, item 3 of a, item 4 of a}
end tell
end timeout
end run
A
