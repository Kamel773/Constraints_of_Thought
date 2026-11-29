import cadquery as cq

# Step 1: Create a square base
square = (
    cq.Workplane('XY')
    .rect(1.5, 1.5)
    .extrude(0.1125)
)

# Step 2: Cut a small central hole
the_part = (
    square
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(0.15)
)

# Export the result as STL
the_part.val().exportStl("CoT_RS.stl")
