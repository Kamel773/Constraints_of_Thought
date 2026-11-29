import cadquery as cq

# Triangle dimensions
base = 0.75
height = 0.75
thickness = 0.03

# Define the triangle vertices in the ZX plane (y = 0)
pts = [
    (0, 0),                    # Origin (base left)
    (base, 0),                 # Base right
    (0, height)                # Top point
]

# Build the triangle in the ZX plane (workplane 'XZ') and extrude along Y
triangle = (
    cq.Workplane('XZ')
      .polyline(pts)
      .close()
      .extrude(thickness, both=False)
)

# Center along Y-axis
triangle = triangle.translate((0, -thickness/2, 0))

# Export as STL
triangle.val().exportStl("CoT_RS.stl")
