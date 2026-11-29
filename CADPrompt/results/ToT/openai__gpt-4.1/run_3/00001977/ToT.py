import cadquery as cq

# Define dimensions
base = 0.20312
height = 0.20312
extrude_height = 0.75

# Define the right triangle points (2D)
p1 = (0, 0)
p2 = (base, 0)
p3 = (0, height)

# Build and extrude the triangle
triangle = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p1])
    .close()
    .extrude(extrude_height)
)

# Rotate -90 degrees about the Y axis
triangle_rotated = triangle.rotate((0, 0, 0), (0, 1, 0), -90)

# Export as STL
triangle_rotated.val().exportStl("ToT.stl")