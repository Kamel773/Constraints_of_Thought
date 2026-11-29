import cadquery as cq

# Main square parameters
length = 1.5
width = 1.5
height = 0.0255

# Inner rectangle (cutout) parameters
inner_length = 0.12
inner_width = 0.24

# Create the main square
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
    # Cut the inner rectangle (extrude cut)
    .faces('>Z').workplane(centerOption='CenterOfBoundBox')
    .rect(inner_length, inner_width, forConstruction=False)
    .cutBlind(-height)
)

# Export as STL
result.val().exportStl("ToT.stl")