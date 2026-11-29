import cadquery as cq

# Rectangle dimensions
length = 0.25
width = 0.75
height = 0.02

# Cylinder dimensions
cyl_dia = 0.07
cyl_rad = cyl_dia / 2
cyl_height = 0.04

# Positioning: Place cylinders on one end (let's choose the -length/2 edge), side by side along the width
# Set a margin from the edge for visual clarity
margin = 0.02
spacing = cyl_dia + 0.01  # minimal gap between cylinders

# Calculate Y positions for the two cylinders, centered along the width but offset for spacing
center_y1 = -spacing / 2
center_y2 = spacing / 2

# Create the rectangular base
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Add first cylinder
result = (
    result
    .faces("<Z")  # Top face of the base
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=( -length/2 + margin + cyl_rad, center_y1, height ))
    .circle(cyl_rad)
    .extrude(cyl_height)
)

# Add second cylinder
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=( -length/2 + margin + cyl_rad, center_y2, height ))
    .circle(cyl_rad)
    .extrude(cyl_height)
)

# Export to STL
result.val().exportStl("CoT.stl")