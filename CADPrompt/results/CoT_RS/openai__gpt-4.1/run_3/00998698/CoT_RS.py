import cadquery as cq
import math

# Parameters
rect_w = 0.5
rect_h = 0.433013
extrude_thick = 0.125
hex_diam = 0.5
hex_radius = hex_diam / 2
leg_extrude = 0.75
triangle_side = 0.125  # Size of the cutout triangles (adjust for clear octagonal cut)

# Step 1: Rectangle Base Sketch
base = (
    cq.Workplane("XY")
    .rect(rect_w, rect_h)
)

# Step 2: Cut right-angle triangles at all four corners to create an octagon
corner_coords = [
    ( rect_w / 2,  rect_h / 2),
    (-rect_w / 2,  rect_h / 2),
    (-rect_w / 2, -rect_h / 2),
    ( rect_w / 2, -rect_h / 2)
]

def triangle_at_corner(x, y, side):
    # Place a right triangle so it's flush with corner, at each corner
    # Triangle vertices: the corner itself, a point in X direction, a point in Y direction
    pts = [
        (0, 0),
        (-math.copysign(side, x), 0),
        (0, -math.copysign(side, y))
    ]
    return pts

# Correction: cutThruAll() requires a solid; so extrude the base first, then cut
# Construct 2D sketch and extrude before corner cutouts
base_sketch = base
base_solid = base_sketch.extrude(extrude_thick)

# Cut the triangles from the corners on the 3D solid
for x, y in corner_coords:
    base_solid = (
        base_solid
        .faces('>Z')
        .workplane(centerOption='CenterOfMass').center(x, y)
        .polyline(triangle_at_corner(x, y, triangle_side)).close()
        .cutBlind(-extrude_thick)
    )

surface = base_solid

# Step 4: Draw two large regular hexagons at opposite ends
# Find midpoints of the short sides (ends) of the top surface
y_offset = (rect_h / 2)
hex_centers = [
    (0,  y_offset, extrude_thick / 2),
    (0, -y_offset, extrude_thick / 2)
]

# Step 5: Extrude hexagonal legs outwards from the ends
legs = (
    cq.Workplane("XY")
    .workplane(offset=extrude_thick / 2)
    .pushPoints([(0,  y_offset), (0, -y_offset)])
    .polygon(6, hex_diam)
    .extrude(leg_extrude)
)

# Step 6: Combine tabletop and legs
result = surface.union(legs)

# Step 7: Export
result.val().exportStl("CoT_RS.stl")
