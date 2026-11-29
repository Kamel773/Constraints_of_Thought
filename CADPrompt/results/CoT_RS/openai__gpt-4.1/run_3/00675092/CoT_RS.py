import cadquery as cq

# Triangle dimensions
base = 0.75       # along Z
height = 0.75     # along X
thickness = 0.03  # along Y

# Define the 2D triangle in the ZX plane (Y=0)
triangle = (
    cq.Workplane("ZX")
    .polyline([
        (0, 0),              # (Z=0, X=0)
        (base, 0),           # (Z=0.75, X=0)
        (0, height),         # (Z=0, X=0.75)
        (0, 0)               # Close the triangle
    ])
    .close()
)

# Extrude along Y (thickness)
prism = triangle.extrude(thickness)

# Center along Y-axis by translating by -thickness/2 in Y
prism = prism.translate((0, -thickness/2, 0))

# Export to STL
prism.val().exportStl("CoT_RS.stl")
