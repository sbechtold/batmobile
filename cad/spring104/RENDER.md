# Rear axle and spring seats

Run Blender 4.3 in a directory with Batmobile-V98-assembly.blend, V102-compound-7T.stl, V102-axle-14T.stl and V104-spring-seat.stl.

    blender -b Batmobile-V98-assembly.blend --python-exit-code 1 -P render.py

The first view hides the shell and substitutes both V102 gears at the nominal V102 placement. The second view removes the near half of both seats only. The shaft remains whole. Yellow seats face inward, between the stationary bearing mount and rotating green hub. No metal washers. Orange is the compound gear.

The spring is illustrative, 0.5 mm wire on a 5.5 mm mean diameter helix. About four turns are estimated from the close-up. The gear-side end angle and pitch are illustrative. Set SECTION_ONLY=1 to render just V104-spring-detail.png. The actual cut end and coil count were not measured. The 6.70161 mm gap less two 0.50 mm floors gives 5.70161 mm installed length at centered travel. These images do not simulate spring force, friction or dynamic fit. No printable parts change.
