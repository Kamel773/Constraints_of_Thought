import cadquery as cq

# Step 1: Create a rectangle and extrude it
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
final_obj = (
    rect.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(hole_diameter)
)

# Export the result as STL
final_obj.val().exportStl("CoT_RS.stl")