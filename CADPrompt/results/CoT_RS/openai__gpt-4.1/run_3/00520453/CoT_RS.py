import cadquery as cq

# Triangle base and height
base = 0.95149
height = 0.15482
extrude_depth = 0.11183

# Calculate the coordinates of the triangle's vertices
# Place base centered at y=0, height upward in +y
a = (-base/2, 0)
b = (base/2, 0)
c = (0, height)

# Create the 2D triangle
triangle = (
    cq.Workplane("XY")
    .polyline([a, b, c, a])
    .close()
)

# Extrude the triangle to make it 3D
result = triangle.extrude(extrude_depth)

# Export as STL
result.val().exportStl("CoT_RS.stl")
