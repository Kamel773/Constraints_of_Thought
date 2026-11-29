import cadquery as cq

# Triangle dimensions
base = 0.75
height = 0.75
thickness = 0.03

# Define the triangle vertices in ZX plane (Y=0)
p1 = (0, 0, 0)            # (X, Y, Z)
p2 = (base, 0, 0)
p3 = (0, 0, height)

# Create the triangle in the ZX plane
triangle = (
    cq.Workplane("XZ")
    .polyline([p1, p2, p3, p1])
    .close()
    .extrude(thickness)
)

# Center the prism along the Y-axis
triangle = triangle.translate((0, -thickness/2, 0))

# Export
triangle.val().exportStl("ToT.stl")