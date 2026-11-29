import cadquery as cq

# Step 1: Sketch a rectangle on the XY plane
length = 0.75
width = 0.4
height = 0.2375
hole_diameter = 0.11875

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2 & 3: Add a hole at the center of the top face
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("MCTS.stl")