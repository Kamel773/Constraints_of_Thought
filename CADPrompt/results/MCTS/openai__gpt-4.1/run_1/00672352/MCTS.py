import cadquery as cq

# Dimensions
length = 0.75
width = 0.375
height = 0.015611
hole_dia = 0.09375
edge_pad = 0.015625

# Step 1: Sketch rectangle and extrude
rect = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Position for the hole on the top face (top-right corner)
hole_x = (length / 2) - edge_pad
hole_y = (width / 2) - edge_pad

# Step 3: Add the hole
result = (
    rect.faces(">Z")
    .workplane()
    .center(hole_x, hole_y)
    .hole(hole_dia)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")