import cadquery as cq

# Define triangle parameters
base_length = 0.95149
height = 0.15482
extrude_depth = 0.11183

# Calculate the coordinates of the isosceles triangle
p1 = (-base_length/2, 0)                   # Left base vertex
p2 = (base_length/2, 0)                    # Right base vertex
p3 = (0, height)                           # Top vertex (isosceles)

# Build the triangle and extrude
result = (
    cq.Workplane('XY')
    .polyline([p1, p2, p3, p1])
    .close()
    .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("CoT.stl")
