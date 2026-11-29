import cadquery as cq

# Create the main base
result = (
    cq.Workplane('XY')
    .rect(1.5, 1.5)
    .fillet(0.157235)  # Move fillet to act on the next solid
    .extrude(0.655147)
)
# Create a recessed area on the top face
result = (
    result
    .faces('>Z').workplane()
    .rect(1.44759, 1.44759)
    .fillet(0.13103)
    .extrude(-0.655147)
)

# Export as STL
result.val().exportStl('CoV.stl')