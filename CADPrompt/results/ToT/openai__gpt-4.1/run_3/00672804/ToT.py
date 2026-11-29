import cadquery as cq

# Create a square base
result = (
    cq.Workplane("XY")
    .rect(1.5, 1.5)
    .extrude(0.1125)
    # Create a small hole in the center
    .faces('>Z').workplane(centerOption='CenterOfMass')
    .hole(0.15)
)

# Export as STL
result.val().exportStl("ToT.stl")