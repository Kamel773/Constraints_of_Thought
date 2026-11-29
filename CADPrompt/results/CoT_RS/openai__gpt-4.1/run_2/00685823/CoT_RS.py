import cadquery as cq

# Dimensions
length = 0.668421
width = 0.334211
height = 0.668421
diameter = 0.2625
radius = diameter / 2

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Position of the top-right corner (assuming center at (0,0))
x_corner = length / 2
z_corner = width / 2

# Make the circular cutout at the top-right corner
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(x_corner, z_corner, 0))
    .circle(radius)
    .cutBlind(-height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")