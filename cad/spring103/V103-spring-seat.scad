// One seat. Print twice, flat side down, lips facing spring when installed.
// Millimeters. Defaults are trial values. Measure before powered use.
spring_od = 7.0;
washer_stack = 1.2; // total thickness of both old washers
gap = 6.70161; // centered V102 geometry
bore = 5.2;
lip = 0.9;
wall = 0.85;
pocket = spring_od + 0.6;
floor_h = washer_stack/2;
r = pocket/2;
b = bore/2;
assert(floor_h>=0.4 && r-b>=0.65);
assert(gap-0.2-washer_stack-2*lip>0.5);
echo("Pocket ID, OD, floor, nominal installed spring height",pocket,2*(r+wall),floor_h,gap-washer_stack);
rotate_extrude($fn=144)
polygon([[b+.16,0],[r+wall-.16,0],[r+wall,.16],
 [r+wall,floor_h+lip-.12],[r+wall-.12,floor_h+lip],
 [r+.12,floor_h+lip],[r,floor_h+lip-.12],[r,floor_h],
 [b+.10,floor_h],[b,floor_h-.1],[b,.16]]);
