import cadquery as cq

# Dimensions
base = 0.75
height = 0.75
thickness = 0.03

# Create right triangle in ZX plane (so coordinates are (x, 0, z))
points = [
    (0, 0),          # (x=0, z=0)
    (base, 0),       # (x=base, z=0)
    (0, height)      # (x=0, z=height)
]

# Make the workplane in the ZX plane
result = (
    cq.Workplane("ZX")
    .polyline(points)
    .close()
    .extrude(thickness)
)

# Center along Y-axis
result = result.translate((0, -thickness / 2, 0))

# Export as STL
result.val().exportStl("ToT.stl")