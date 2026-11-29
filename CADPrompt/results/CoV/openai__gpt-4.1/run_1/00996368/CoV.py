import cadquery as cq
import math

w = 0.399631
h = 0.091591
ext = 0.133054
hex_w = 0.188808
hex_len = w * 2 / 3
hex_cy = h / 2
hex_r = hex_w / 2

# Start profile at (0,0), go around rectangle
profile = (
    cq.Workplane('XY')
    .moveTo(0, 0)
    .lineTo(w, 0)
    .lineTo(w, h)
    .lineTo(0, h)
    .close()
)

# Build semi-hexagon points (angles -90, -30, +30 degrees about center (a/2,hex_cy))
semi_hex_points = []
a = hex_len
center_x = a/2
center_y = hex_cy
for i in range(3):
    ang = math.radians(-90 + 60 * i)
    x = center_x + hex_r * math.cos(ang)
    y = center_y + hex_r * math.sin(ang)
    semi_hex_points.append((x, y))

# Draw semi-hexagon, starting at the first point
profile = profile.moveTo(*semi_hex_points[0])
for pt in semi_hex_points[1:]:
    profile = profile.lineTo(*pt)
profile = profile.close()

result = profile.extrude(ext)
result.val().exportStl('CoV.stl')