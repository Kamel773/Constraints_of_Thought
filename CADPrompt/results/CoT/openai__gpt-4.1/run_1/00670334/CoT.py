import cadquery as cq

# Step 1: Create a rectangle and extrude it
length = 0.75
width = 0.4
height = 0.2375
hole_diameter = 0.11875

# Create the base box
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Add a centered circular hole
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT.stl")