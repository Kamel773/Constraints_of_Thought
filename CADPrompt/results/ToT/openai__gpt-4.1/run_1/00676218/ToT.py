import cadquery as cq

# Dimensions
town_length = 1.5
square_height = 0.023438
margin = 0.05625
inner_length = town_length - 2*margin

# Base square
result = (
    cq.Workplane('XY')
    .rect(town_length, town_length)
    .extrude(square_height)
)

# Top smaller square
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(inner_length, inner_length)
    .extrude(square_height)
)

# Export as STL
result.val().exportStl("ToT.stl")