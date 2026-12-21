# V30 side profile and staggered tires

Run `sh cad/profile30/rebuild.sh` from the checkout root with the [parent prerequisites](../flat29/README.md). Reserve 5 GB for intermediate geometry. [Print list](PRINT.md). The output is build/m30/Batmobile-V30-complete.zip. Mesh jobs depend on the pinned software. Review differences before changing release hashes.

The front-wheel-drive build uses a 3 mm lift from the early 20 mm front setup. The chassis, bearing supports, gear pockets, cover and motor move as a group relative to V28. The 26 mm tire uses the V29 torque keys, snap flange and socket geometry. The rear wheels are unchanged. All checks use road Z0. Both print STLs translate down 3 mm.

The upper body starts with V26. frame and join form a new nested ledge and drop paths. finish and refine clean the booleans and subdivide the long panels. shape applies the reference-based curves. repair reconstructs the solid at 0.18 × 0.18 × 0.175 spacing. fair recovers surface definition. guard adds screw-tip relief and rolls back local fairing where overlap flags a contact. Intermediate probes are expected to flag contacts. The final probe must pass. Nominal insert seats are 3.2 and the deeper tip relief is about 2.47 in the reconstructed mesh. The process can leave shallow surface ripples. Inspect the slicer, especially fine details and thin walls. No uniform 2 mm minimum wall claim.

mechanics uses exact chassis solid intersections. check samples vertical removal on a 0.25 grid and inspects mesh connectivity and bed area. overlap tests nonadjacent triangle candidates. These tests do not establish physical torque, fit or support removal.

## Rear-drive feasibility only

layout rotates legacy drive envelopes 180 degrees about Z and raises them to match the rear axle. Try the 54 × 27 battery envelope at X −30 and shift the motor bridge 7 mm rearward. The shell ceiling samples suggest room at existing width. The 0.17 and 1.42 mm estimates are vertex samples, sensitive to grid resolution. A new plate would need revised bearing supports, strap columns, cable routing and checks of the switch, second clip, screw heads, gear engagement and assembly path. This option is outside the print package.
