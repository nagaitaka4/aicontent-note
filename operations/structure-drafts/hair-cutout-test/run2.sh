#!/bin/bash
# run2.sh 写真の記号 方式
H=/private/tmp/claude-501/s/868903438020/scratchpad/hair
P=/Users/nagaitakashi/Documents/GitHub/aicontent-note/operations/review-packs
mkdir -p "$P/hair-out"
osascript - "$H/cut2.jsx" "$P/hair-photos/$1.jpg" "$P/hair-out/$1" "$2" <<'E'
on run a
set js to read (POSIX file (item 1 of a)) as «class utf8»
with timeout of 90 seconds
tell application "/Applications/Adobe Photoshop 2027/Adobe Photoshop 2027.app"
return do javascript js with arguments {item 2 of a, item 3 of a, item 4 of a}
end tell
end timeout
end run
E
