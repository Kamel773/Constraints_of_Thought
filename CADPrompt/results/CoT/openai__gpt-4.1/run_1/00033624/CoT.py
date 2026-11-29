import cadquery as cq

# Dimensions
length = 0.21429
width = 0.75
height = 0.21429
hole_diameter = 0.05371
edge_padding = 0.048699

# Create the rectangular base
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Calculate hole positions (along X axis, centered on Y)
hole_x_offset = (length / 2) - edge_padding
hole_positions = [
    ( hole_x_offset, 0),
    (-hole_x_offset, 0)
]

# Add holes
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT.stl")
