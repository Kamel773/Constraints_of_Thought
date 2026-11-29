import cadquery as cq

# Dimensions
base_size = 1.5
margin = 0.05625
small_size = base_size - 2 * margin
height = 0.023438

# Create the base square and extrude
base = (
    cq.Workplane("XY")
    .rect(base_size, base_size)
    .extrude(height)
)

# Create the smaller square and extrude on top of the base
smaller = (
    cq.Workplane("XY")
    .rect(small_size, small_size)
    .extrude(height)
    .translate((0, 0, height))
)

# Combine the two solids
result = base.union(smaller)

# Export as STL
result.val().exportStl("CoT_RS.stl")