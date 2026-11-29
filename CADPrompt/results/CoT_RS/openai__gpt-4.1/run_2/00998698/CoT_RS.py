import cadquery as cq
import math

# Parameters
rect_w = 0.5
rect_h = 0.433013
extrude_thickness = 0.125
hex_diam = 0.5
hex_radius = hex_diam / 2
leg_extrude = 0.75
triangle_leg = 0.0625  # Cut size for the right triangle at each corner

# Step 1: Create and extrude the main rectangle
result = cq.Workplane("XY").rect(rect_w, rect_h).extrude(extrude_thickness)

# Step 2: Cut small right-angle triangles at each top and bottom corner to create an octagonal prism
# The rectangle is centered at (0,0), so corners are:
corners = [
    (rect_w/2, rect_h/2),
    (-rect_w/2, rect_h/2),
    (-rect_w/2, -rect_h/2),
    (rect_w/2, -rect_h/2)
]
# For each corner, cut a right triangle prism through the thickness
for x_sign, y_sign in [(1,1), (-1,1), (-1,-1), (1,-1)]:
    # Build the triangle sketch at origin (local), then move to corner
    tri = (
        cq.Workplane("XY")
        .moveTo(0,0)
        .lineTo(-x_sign*triangle_leg, 0)
        .lineTo(0, -y_sign*triangle_leg)
        .close()
        .extrude(extrude_thickness + 0.01)  # add slight over-extrusion for robust cut
    )
    # Cut triangle prism at correct corner:
    result = result.cut(
        tri.translate((x_sign*rect_w/2, y_sign*rect_h/2, 0))
    )

# Step 3: Place two large regular hexagons on opposite ends
# The short sides are along the Y direction, so ends are along the X axis
hex_centers = [
    (rect_w/2, 0, extrude_thickness),
    (-rect_w/2, 0, extrude_thickness)
]
for center in hex_centers:
    hex_sketch = (
        cq.Workplane("XY")
        .transformed(offset=(center[0], center[1], center[2]))
        .polygon(6, hex_diam)
    )
    result = result.union(
        hex_sketch.extrude(leg_extrude)
    )

# Export the result
result.val().exportStl("CoT_RS.stl")
