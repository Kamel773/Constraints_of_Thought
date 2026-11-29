import cadquery as cq

# Dimensions
upright_width = 0.416667
horizontal_width = 0.083333
upright_height = 0.475
horizontal_length = 1.0  # arbitrary length for the table top
spacing = horizontal_length - 2 * upright_width  # distance between uprights
hole_diameter = 0.1375

# Sketch the "U"-shaped profile in the XY plane
result = (
    cq.Workplane("XY")
    # Start at bottom left of left upright
    .moveTo(0, 0)
    .lineTo(0, upright_height)
    .lineTo(upright_width, upright_height)
    .lineTo(upright_width, horizontal_width)
    .lineTo(upright_width + spacing, horizontal_width)
    .lineTo(upright_width + spacing, upright_height)
    .lineTo(upright_width + spacing + upright_width, upright_height)
    .lineTo(upright_width + spacing + upright_width, 0)
    .close()
    .extrude(horizontal_width)
)

# Place the hole at the center of the horizontal surface (table top)
hole_x = (upright_width + spacing/2)
hole_y = upright_height
hole_z = horizontal_width / 2

result = (
    result.faces('>Y')
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("ToT.stl")