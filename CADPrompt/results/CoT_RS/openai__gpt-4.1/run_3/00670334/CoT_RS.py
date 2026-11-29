import cadquery as cq

# Step 1: Create a rectangle sketch and extrude
length = 0.75
width = 0.4
height = 0.2375
rect = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Add a centered circular hole
hole_diameter = 0.11875
result = (
    rect.faces('>Z')
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter)
)

# Export the result
result.val().exportStl("CoT_RS.stl")