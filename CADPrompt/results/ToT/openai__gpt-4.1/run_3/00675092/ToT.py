import cadquery as cq

# Parameters
base = 0.75
height = 0.75
thickness = 0.03

# Define the right triangle in the ZX plane (Y=0)
triangle_pts = [
    (0, 0),              # Point A (Z=0, X=0)
    (base, 0),           # Point B (Z=base, X=0)
    (0, height)          # Point C (Z=0, X=height)
]

# Make the triangle wire in the ZX plane, then extrude along Y
triangle = (
    cq.Workplane("ZX")
      .polyline(triangle_pts)
      .close()
      .extrude(thickness, both=False)
)

# Center along Y (thickness direction)
triangle = triangle.translate((0, -thickness/2, 0))

# Export as STL
triangle.val().exportStl("ToT.stl")