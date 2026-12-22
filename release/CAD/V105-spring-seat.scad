// One rear spring cup in mm. Print twice, annulus down.
hex_af=4.30;
contact_id=5.20;
contact_od=7.00;
relief=0.20;
seat=0.50;
lip=0.90;
pocket=6.40;
outer=8.10;
assert(contact_id>2*hex_af/sqrt(3) && contact_od<outer);
assert(seat-relief>=0.29);
difference(){
 rotate_extrude($fn=144)
 polygon([[0,relief],[contact_id/2-.10,relief],[contact_id/2,0],
          [contact_od/2,0],[contact_od/2+relief,relief],
          [outer/2-.12,relief],[outer/2,relief+.12],
          [outer/2,seat+lip-.12],[outer/2-.12,seat+lip],
          [pocket/2+.12,seat+lip],[pocket/2,seat+lip-.12],
          [pocket/2,seat],[0,seat]]);
 translate([0,0,-1]) cylinder(h=seat+lip+2,d=2*hex_af/sqrt(3),$fn=6);
}

