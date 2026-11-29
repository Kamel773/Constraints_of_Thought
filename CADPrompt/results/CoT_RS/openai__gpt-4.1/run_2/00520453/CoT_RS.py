import cadquery as cq

# Triangle parameters
base = 0.95149
height = 0.15482
extrude_depth = 0.11183

# Calculate triangle vertices (isosceles, base on X axis, centered at origin)
half_base = base / 2
v1 = (-half_base, 0)
v2 = (half_base, 0)
v3 = (0, height)

# Build 2D triangle
triangle = (
    cq.Workplane("XY")
    .polyline([v1, v2, v3, v1])
    .close()
)

# Extrude to make 3D
result = triangle.extrude(extrude_depth)

# Export as STL
result.val().exportStl("CoT_RS.stl")
