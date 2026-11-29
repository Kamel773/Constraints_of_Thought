import cadquery as cq
import math

rect_width = 0.399631
rect_height = 0.091591
hex_length = (2/3) * rect_width
hex_max_width = 0.188808
extrude_height = 0.133054

# Calculate hexagon side
hex_side = hex_max_width / math.sqrt(3)

# Center of hexagon
cx = hex_length / 2
cy = -hex_max_width / 2

# Get all 6 hexagon vertices
hex_pts = [
    (
        cx + hex_side * math.cos(math.radians(60 * i)),
        cy + hex_side * math.sin(math.radians(60 * i))
    )
    for i in range(6)
]

# Select only the semi-hexagon points below the center and in range
semihex_pts = [
    p for p in hex_pts 
    if (p[1] <= cy + 1e-8) and (0 - 1e-8 <= p[0] <= hex_length + 1e-8)
]

# Sort these points from right to left (descending x)
semihex_pts = sorted(semihex_pts, key=lambda p: -p[0])

# Build the profile: rectangle perimeter, then semihex segment, then base
profile = [
    (0, 0),
    (rect_width, 0),
    (rect_width, rect_height),
    (0, rect_height),
    (0, 0),
    (hex_length, 0),
]
profile.extend(semihex_pts)
profile.append((0, 0))

# Make shape
result = cq.Workplane('XY').polyline(profile).close().extrude(extrude_height)

# Export as STL
cq.exporters.export(result, 'CTP.stl')