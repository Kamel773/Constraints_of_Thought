import cadquery as cq

# Step 1: Sketch the rectangle on the XY plane
length = 0.75
width = 0.4
height = 0.2375
hole_diameter = 0.11875

# Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Add the centered circular hole on the top face
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("MCTS.stl")