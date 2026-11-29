import cadquery as cq

# Dimensions
base = 0.95149
height = 0.15482
extrude_height = 0.11183

# Calculate the triangle vertices
# Place base on X axis, centered at (0,0)
v1 = (-base/2, 0)
v2 = (base/2, 0)
v3 = (0, height)

# Create the 2D triangle
triangle = (
    cq.Workplane("XY")
    .polyline([v1, v2, v3, v1])
    .close()
)

# Extrude to 3D
result = triangle.extrude(extrude_height)

# Export as STL
result.val().exportStl("CoT.stl")