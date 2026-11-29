import cadquery as cq

# Triangle parameters
base = 0.75
height = 0.75
thickness = 0.03

# Define the 2D right triangle in the ZX plane (XY in sketch, we'll rotate later)
triangle_points = [
    (0, 0),                 # Vertex 1
    (base, 0),              # Vertex 2
    (0, height),            # Vertex 3
]

# Create the 2D triangle sketch
triangle = (
    cq.Workplane('XY')
    .polyline(triangle_points)
    .close()
)

# Extrude to create prism
prism = triangle.extrude(thickness)

# Rotate so triangle lies in ZX plane (around X axis by 90 deg)
prism = prism.rotate((0, 0, 0), (1, 0, 0), 90)

# Translate to center along Y-axis
prism = prism.translate((0, -thickness/2, 0))

# Export to STL
prism.val().exportStl("CoT.stl")
