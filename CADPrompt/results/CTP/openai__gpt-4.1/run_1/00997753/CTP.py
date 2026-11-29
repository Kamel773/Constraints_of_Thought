import cadquery as cq

# Create the base solid
result = (
    cq.Workplane('XY')
    .rect(1.5, 1.5)
    .extrude(0.655147)
)

# Add the cut on top face
result = (
    result
    .faces('>Z')
    .workplane()
    .rect(1.44759, 1.44759)
    .cutBlind(-0.655147)
)

# Apply fillet ONLY to vertical edges (not all, as some are too short/sharp after cut)
# We'll filter for vertical edges along Z
result = result.edges("|Z").fillet(0.13103)

# Center the object in Z as per the original translate
result = result.translate((0, 0, 0.655147 / 2))

result.val().exportStl('CTP.stl')