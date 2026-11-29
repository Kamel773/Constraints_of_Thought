import cadquery as cq
import math

width = 0.399631
height = 0.091591
extrude_len = 0.133054
hex_len = width * 2 / 3
hex_width = 0.188808

# Rectangle points
p1 = (0, 0)
p2 = (width, 0)
p3 = (width, height)
p4 = (0, height)

# Semi-hexagon points (half regular hex, bottom edge):
hx = hex_len
hy = -hex_width / 2
center_y = 0

# The three vertices below the edge (relative to p1):
h1 = (0, 0)
h2 = (hx / 4, math.tan(math.radians(30)) * (hex_width / 2))
h3 = (hx / 2, hex_width / 2)
h4 = (3 * hx / 4, math.tan(math.radians(30)) * (hex_width / 2))
h5 = (hx, 0)

# Build the profile: (make sure coordinates are correct and contiguous)
pts = [p1, h2, h3, h4, h5, p2, p3, p4]

result = cq.Workplane('XY').polyline(pts).close().extrude(extrude_len)

result.val().exportStl('CoV.stl')