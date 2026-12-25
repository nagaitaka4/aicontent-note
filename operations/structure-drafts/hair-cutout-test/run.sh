#!/bin/bash
# run.sh 入力名 方式
D=/private/tmp/claude-501/s/868903438020/scratchpad/hair
osascript - "$D/cut.jsx" "$D/$1.jpg" "$D/out_$1_$2.psd" "$D/out_$1_$2.png" "$2" <<'E'
on run a
set js to read (POSIX file (item 1 of a)) as «class utf8»
with timeout of 90 seconds
tell application "/Applications/Adobe Photoshop 2027/Adobe Photoshop 2027.app"
return do javascript js with arguments {item 2 of a, item 3 of a, item 4 of a, item 5 of a}
end tell
end timeout
end run
E
