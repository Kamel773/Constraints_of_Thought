import cadquery as cq

# Define base and height of the right triangle
base = 0.20312
height = 0.20312
extrude_height = 0.75

# Create a right triangle in the XY plane
triangle = (
    cq.Workplane('XY')
    .polyline([(0, 0), (base, 0), (0, height), (0, 0)])
    .close()
    .extrude(extrude_height)
)

# Rotate the solid -90 degrees around Y axis
triangle_rotated = triangle.rotate((0, 0, 0), (0, 1, 0), -90)

# Export to STL
triangle_rotated.val().exportStl("CoT.stl")