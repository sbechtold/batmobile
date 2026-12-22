set -e
./squashfs-root/AppRun --load-settings "machine.json;process.json" --load-filaments "filament.json" --arrange 0 --orient 0 --export-3mf base.3mf input.3mf > log 2>&1
