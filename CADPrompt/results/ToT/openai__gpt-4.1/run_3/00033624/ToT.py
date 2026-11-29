import cadquery as cq

# Rectangle dimensions (in units)
length = 0.21429
width = 0.75
height = 0.21429

# Hole parameters
hole_diameter = 0.05371
edge_padding = 0.048699

# Compute x-positions for hole centers
hole_x_offset = (length / 2) - edge_padding
hole_positions = [(-hole_x_offset, 0), (hole_x_offset, 0)]

# Create the base box
result = (
    cq.Workplane('XY')
    .box(length, width, height)
)

# Add holes
for x, y in hole_positions:
    result = (
        result.faces('>Z')
        .workplane(centerOption='CenterOfMass')
        .pushPoints([(x, y)])
        .hole(hole_diameter)
    )

# Export the result as STL
result.val().exportStl("ToT.stl")