import cadquery as cq
import math

# Parameters
table_length = 0.5
table_width = 0.433013
extrude_height = 0.125
hex_diameter = 0.5
hex_radius = hex_diameter / 2
leg_height = 0.75

# Calculate triangle cut size for octagonal corners
# The cut is a right triangle at each corner
# Each triangle leg is 'trim', chosen so that the octagon is regular
# For a rectangle, the largest regular octagon is made by cutting 'trim' from each corner,
# where trim = (min(length, width)) * (1 - 1 / sqrt(2))
trim = min(table_length, table_width) * (1 - 1 / math.sqrt(2))

# Rectangle's base points
p0 = (0, 0)
p1 = (table_length, 0)
p2 = (table_length, table_width)
p3 = (0, table_width)

# Function to trim a given corner by 'trim' amount
def trim_corner(pt, dx, dy):
    return (
        (pt[0] + dx * trim, pt[1] + dy * trim),
        (pt[0] + dx * trim, pt[1]),
        (pt[0], pt[1] + dy * trim)
    )

# Compute octagon points (trim corners)
oct_pts = [
    (p0[0] + trim, p0[1]),
    (p1[0] - trim, p1[1]),
    (p1[0], p1[1] + trim),
    (p2[0], p2[1] - trim),
    (p2[0] - trim, p2[1]),
    (p3[0] + trim, p3[1]),
    (p3[0], p3[1] - trim),
    (p0[0], p0[1] + trim)
]

# Center the shape at the origin for symmetry
oct_pts = [(x - table_length/2, y - table_width/2) for (x, y) in oct_pts]

# Create the tabletop octagonal surface
table = (
    cq.Workplane('XY')
    .polyline(oct_pts).close()
    .extrude(extrude_height)
)

# Position hexagonal legs on X axis, centered at both ends
# The octagonal plate is extruded up, so place legs at top and bottom surface
leg_offset_x = (table_length/2 - trim/2)
leg_centers = [(-leg_offset_x, 0), (leg_offset_x, 0)]

for cx, cy in leg_centers:
    table = (
        table.faces('>Z')
        .workplane(centerOption='CenterOfMass')
        .transformed(offset=(cx, cy, 0))
        .polygon(6, hex_diameter)
        .extrude(leg_height, both=True)
    )

# Export the result as STL
table.val().exportStl("ToT.stl")