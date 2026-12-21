set -eu
cd build/m97
panel(){
 convert -size 2460x150 xc:'#19232f' -fill "$3" -font DejaVu-Sans-Bold -pointsize 62 -gravity West -annotate +90+0 "$2" "$1-title.png"
 convert "$1.png" -stroke '#bac6d2' -strokewidth 3 -draw "line 0,612 2460,612" -stroke "$3" -strokewidth 4 -draw "line 1040,$4 1430,$4 line 1235,$4 1235,612 line 1040,612 1430,612" "$1-full.png"
 convert "$1-full.png" -crop 820x146+820+481 +repage -resize 300% "$1-in.png"
 convert -size 2460x120 xc:'#19232f' -fill white -font DejaVu-Sans -pointsize 52 -gravity West -annotate +90+0 "Center of chassis    /    3× detail            $5" "$1-text.png"
 convert "$1-title.png" "$1-full.png" "$1-text.png" "$1-in.png" -append "$1-panel.png"
}
panel before "V95     /     3 mm ground clearance" '#ffce80' 582 'Switch tip    1.0 mm'
panel after "V97     /     5 mm ground clearance" '#71ead4' 562 'Switch tip    5.4 mm'
convert before-panel.png -size 16x1412 xc:'#121822' after-panel.png +append -resize 3200 -quality 95 Batmobile-V97-profiles.jpg
convert assembled.png deck.png -append -resize 1800 -quality 94 Batmobile-V97-assembly.jpg
