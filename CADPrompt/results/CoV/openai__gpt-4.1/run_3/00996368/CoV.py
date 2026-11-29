import cadquery as cq
import math
w = 0.399631
h = 0.091591
hex_len = 2/3 * w
hex_w = 0.188808
extrude_h = 0.133054
# Rectangle points: bottom left (0,0), bottom right (w,0), top right (w,h), top left (0,h)
# Semi-hexagon points along bottom: left end (0,0), right end (hex_len,0)
# Semi-hexagon center along (hex_len/2,0), so construct three points offset down by hex_w/2 at angles -60, -90, -120 deg from start to end
center_x = hex_len / 2
center_y = 0
r = hex_w / 2
# Points for semi-hex:
pA = (0, 0)
theta1 = math.radians(-60)
pB = (center_x + r * math.cos(theta1), center_y + r * math.sin(theta1))
theta2 = math.radians(-90)
pC = (center_x + r * math.cos(theta2), center_y + r * math.sin(theta2))
theta3 = math.radians(-120)
pD = (center_x + r * math.cos(theta3), center_y + r * math.sin(theta3))
pE = (hex_len, 0)
# Now build profile:
wp = (
    cq.Workplane('XY')
    .moveTo(*pA)
    .lineTo(*pB)
    .lineTo(*pC)
    .lineTo(*pD)
    .lineTo(*pE)
    .lineTo(w, 0)
    .lineTo(w, h)
    .lineTo(0, h)
    .close()
)
result = wp.extrude(extrude_h)
result.val().exportStl('CoV.stl')