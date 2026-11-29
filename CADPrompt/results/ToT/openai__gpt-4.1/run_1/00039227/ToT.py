import cadquery as cq

# Parameters
cyl_diameter = 1.27949
cyl_height = 1.0  # arbitrary height, since not specified
rect_length = 0.787604
rect_width = 0.506095

# Create the cylinder
result = (
    cq.Workplane("XY")
    .circle(cyl_diameter/2)
    .extrude(cyl_height)
)

# Cut the centered rectangle through the cylinder
result = (
    result
    .faces('>Z').workplane(centerOption='CenterOfMass')
    .rect(rect_length, rect_width, centered=True)
    .cutBlind(-cyl_height)
)

# Export to STL
result.val().exportStl("ToT.stl")