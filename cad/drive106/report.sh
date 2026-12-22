set -e
{
 sha256sum V102-compound-7T.stl V105-spring-seat.stl V106-axle-14T.stl
 cat mesh.log play.log contact.log assembly.log
 python sections.py
 head -10 test.gcode
 python verify.py
 python paths.py ../h2d/test.gcode
} >evidence.txt
