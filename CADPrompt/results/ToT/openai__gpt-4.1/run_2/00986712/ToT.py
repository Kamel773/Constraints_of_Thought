import cadquery as cq

# Parameters
enclosure_length = 0.875
enclosure_width = 0.15
extrude_height = 1.5
fillet_radius = 0.25
hole_dia = 0.3
padding = -0.639071

# Create initial rectangle
rect = (
    cq.Workplane("XY")
    .rect(enclosure_length, enclosure_width)
)

# Fillet two corners on the same long edge (let's choose the lower edge at Y = -enclosure_width/2)
# Get the vertices along Y = -enclosure_width/2
rect = (
    rect.vertices("Y == -%f" % (enclosure_width/2)).fillet(fillet_radius)
)

# Extrude
solid = rect.extrude(extrude_height)

# Calculate hole positions
# Holes are on the same side as the rounded corners (Y = -enclosure_width/2),
# near the corners, but offset by padding from the ends and from the bottom face.
hole_y = -enclosure_width/2 + 0.0001  # Slight offset to ensure on the face
hole_x1 = -enclosure_length/2 + padding
hole_x2 = enclosure_length/2 - padding
hole_z = padding  # Position up from the bottom face

# Add holes
solid = (
    solid.faces("<Y")  # Select the -Y face
    .workplane(centerOption="CenterOfMass")
    .pushPoints([
        (hole_x1, hole_z),
        (hole_x2, hole_z)
    ])
    .hole(hole_dia)
)

# Export
solid.val().exportStl("ToT.stl")