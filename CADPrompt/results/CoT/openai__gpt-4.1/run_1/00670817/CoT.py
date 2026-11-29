import cadquery as cq

# Step 1: Create a base circle with diameter 1.5 units
cylinder = (
    cq.Workplane("XY")
    .circle(1.5 / 2)
    .extrude(0.113636)
)

# Step 2: Cut a central hole with diameter 0.738636 units through the cylinder
result = (
    cylinder
    .faces('>Z').workplane(centerOption="CenterOfMass")
    .hole(0.738636, depth=0.113636)
)

# Export as STL
result.val().exportStl("CoT.stl")