# V176 · Final print set

[Gear plate](V176-PETG-CF-Gears.3mf) · [Drive setup](Drive.md) · [Release assets](https://github.com/sbechtold/batmobile/releases/tag/v176)

Print the V102 compound and V106 bicone once together. Select PETG-CF for both in the slicer. The 3MF is geometry only. Keep the existing V105 cup when replacing just the gears.

For a full build open 00 START HERE.txt in Batmobile-V176-Complete.zip. This set pairs the original V174 shell with the E chassis, F caps, I split rear axle, two MR106ZZ bearings, one spring cup and V175 narrow wheels. The wide rims interfere. Retain the V95 front and V123 hatch. The gear pair still needs a printed mesh and wear check.

Source 57011ffa776578ddb322e43c52c9b6bfcd7a5012. To rebuild, put the v174 release asset Batmobile-V174-Complete.zip in the repository root and run python3 kit176/build.py. It checks five source archives, compares all gear vertices and faces, verifies closed edges and checks every output file after reopening the ZIP. Use the included SHA256SUMS.txt to verify extracted files. The GitHub source archives alone omit the shell release asset.
