import cadquery as cq

# Triangle parameters
base = 0.95149
height = 0.15482
extrude_depth = 0.11183

# Calculate the three vertices of the isosceles triangle (centered at origin)
half_base = base / 2
vertices = [
    (-half_base, 0),         # Left base
    (half_base, 0),          # Right base
    (0, height)              # Top vertex
]

# Create the 2D triangle and extrude it
result = (cq.Workplane("XY")
    .polyline(vertices)
    .close()
    .extrude(extrude_depth)
)

# Export to STL
result.val().exportStl("ToT.stl")