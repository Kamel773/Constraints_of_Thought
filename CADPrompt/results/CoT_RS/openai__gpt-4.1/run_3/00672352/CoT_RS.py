import cadquery as cq

# Parameters
total_length = 0.75
width = 0.375
height = 0.015611
hole_dia = 0.09375
padding = 0.015625

# Step 1: Create the base rectangle and extrude it
base = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(height)
)

# Step 2: Calculate hole center position (top right corner, padded)
hole_x = (total_length / 2) - padding
hole_y = (width / 2) - padding

# Step 3: Add the hole
result = (
    base.faces(">Z")
    .workplane()
    .pushPoints([(hole_x, hole_y)])
    .hole(hole_dia)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")