import cadquery as cq
from math import sqrt

# Parameters
rect_width = 0.5
rect_height = 0.433013
chamfer_leg = 0.0625  # Size of the right-angle triangle legs to cut off (adjusted for a clear octagon)
top_thickness = 0.125
hex_diameter = 0.5  # across flats
leg_height = 0.75

# Step 1: Construct the rectangle and chamfer the corners
# IMPORTANT: chamfer needs to be called after a *solid* has been created, not just on a 2D sketch.
sketch = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .extrude(top_thickness)
    .chamfer(chamfer_leg)
)

# Step 2: The octagonal prism is the chamfered block
oct_prism = sketch

# Step 3: Draw two identical hexagons on opposite ends, aligned
# The short edges are at y = +rect_height/2 and y = -rect_height/2
half_h = rect_height / 2
hex1_center = (0, half_h)
hex2_center = (0, -half_h)

# Step 4: Extrude both hexagons outwards to form legs (columns)
hex1 = (
    cq.Workplane("XY")
    .workplane(offset=top_thickness)
    .center(*hex1_center)
    .polygon(6, hex_diameter)
    .extrude(leg_height)
)
hex2 = (
    cq.Workplane("XY")
    .workplane(offset=0)  # base of prism
    .center(*hex2_center)
    .polygon(6, hex_diameter)
    .extrude(-leg_height)
)

# Combine all parts
result = oct_prism.union(hex1).union(hex2)

# Export to STL
result.val().exportStl("Const.stl")