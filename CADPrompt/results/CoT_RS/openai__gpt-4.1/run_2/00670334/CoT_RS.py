import cadquery as cq

# Step 1: Create the base rectangle and extrude it
length = 0.75
width = 0.4
height = 0.2375
base = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Step 2: Add a circular hole at the center
hole_diameter = 0.11875
result = (
    base
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")