import cadquery as cq

# Parameters
top_base = 0.95149
height = 0.15482
extrude_depth = 0.11183

# Calculate half base
half_base = top_base / 2.0

# Define triangle points (isosceles, base at y=0)
p1 = (-half_base, 0)
p2 = (half_base, 0)
p3 = (0, height)

# Create 2D triangle
triangle = cq.Workplane('XY').polyline([p1, p2, p3, p1]).close()

# Extrude
result = triangle.extrude(extrude_depth)

# Export as STL
result.val().exportStl("ToT.stl")