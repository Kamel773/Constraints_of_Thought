import cadquery as cq

# Step 1: Create the cylinder
cylinder = cq.Workplane("XY").circle(1.27949 / 2).extrude(1)

# Step 2: Cut the rectangular pocket through the entire cylinder
result = (
    cylinder
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(0.787604, 0.506095)
    .cutThruAll()
)

# Export the result to STL
result.val().exportStl("CoT_RS.stl")
