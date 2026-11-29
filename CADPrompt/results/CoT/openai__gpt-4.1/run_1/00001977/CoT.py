import cadquery as cq

# Define parameters
base = 0.20312
height = 0.20312
thickness = 0.75

# Create a right triangle in the XY plane
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (base, 0), (0, height), (0, 0)])
    .close()
    .extrude(thickness)
)

# Rotate the resulting 3D object by -90 degrees around the Y-axis
rotated_triangle = triangle.rotate((0, 0, 0), (0, 1, 0), -90)

# Export as STL
rotated_triangle.val().exportStl("CoT.stl")
