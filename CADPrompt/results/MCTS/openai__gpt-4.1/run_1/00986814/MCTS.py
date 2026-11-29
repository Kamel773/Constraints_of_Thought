import cadquery as cq

# Parameters
rect_length = 0.25
rect_width = 0.75
rect_height = 0.02
cyl_diameter = 0.07
cyl_radius = cyl_diameter / 2
cyl_height = 0.04

# Positioning: Place both cylinders on one end (let's choose the short edge at y = -rect_width/2)
# Center cylinders along the width, side by side, with minimal clearance between them.
# Place both with centers aligned at the end (x = -rect_length/2 + cyl_radius)
# For side-by-side, offset along y by +/- (distance/2), so the centers don't overlap.
# We'll add a small gap between the cylinders for clarity (say 0.01 units total)
gap = 0.01
center_to_center = cyl_diameter + gap
cyl1_y = -center_to_center/2
cyl2_y = center_to_center/2
cyl_x = -rect_length/2 + cyl_radius  # Place at one end

# 1. Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# 2. On the top face, sketch and extrude two cylinders
result = (
    result.faces("+Z")
    .workplane()
    .pushPoints([
        (cyl_x, cyl1_y),
        (cyl_x, cyl2_y)
    ])
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")