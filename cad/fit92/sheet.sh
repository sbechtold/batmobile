set -eu
cd build/m92
caption(){
 convert -size 1800x90 xc:'#202938' -font DejaVu-Sans-Bold -pointsize 34 -fill white -gravity West -annotate +42+0 "$2" "$1.miff"
}
caption a 'V91     /     Nominal seated position with the current chassis'
caption b 'Hood interference     /     Orange motor can and red retainers'
caption c 'Chassis     /     One-piece gear cover, split bearings and H2D wheels'
convert a.miff assembled.png b.miff hood.png c.miff chassis.png -append -quality 94 Batmobile-V92-fit-views.jpg
