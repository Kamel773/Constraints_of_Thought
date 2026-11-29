import cadquery as cq

# Dimensions
t_base = 0.95149
height = 0.15482
extrude_depth = 0.11183

# Calculate triangle vertices (isosceles, base centered at origin)
half_base = t_base / 2
p1 = (-half_base, 0)
p2 = (half_base, 0)
p3 = (0, height)

# Create 2D triangle
triangle = (
    cq.Workplane('XY')
    .polyline([p1, p2, p3, p1])
    .close()
)

# Extrude to 3D
result = triangle.extrude(extrude_depth)

# Export as STL
result.val().exportStl("CoT.stl")