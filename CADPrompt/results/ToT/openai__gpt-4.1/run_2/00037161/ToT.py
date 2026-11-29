import cadquery as cq

# Dimensions
outer_length = 1.5
outer_width = 1.5
height = 0.0255
inner_length = 0.12
inner_width = 0.24

# Create the outer square
result = (
    cq.Workplane("XY")
    .box(outer_length, outer_width, height, centered=(True, True, False))
    # Cut the inner rectangle
    .faces('>Z').workplane(centerOption='CenterOfMass')
    .rect(inner_length, inner_width, centered=True)
    .cutBlind(-height)
)

# Export as STL
result.val().exportStl("ToT.stl")