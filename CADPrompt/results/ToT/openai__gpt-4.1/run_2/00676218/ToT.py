import cadquery as cq

# Dimensions
square_size = 1.5
height = 0.023438
margin = 0.05625
smaller_square_size = square_size - 2 * margin

# Base square
base = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(height)
)

# Top, smaller square
smaller = (
    cq.Workplane("XY")
    .rect(smaller_square_size, smaller_square_size)
    .extrude(height)
    .translate((0, 0, height))
)

# Combine the two solids
result = base.union(smaller)

# Export to STL
result.val().exportStl("ToT.stl")