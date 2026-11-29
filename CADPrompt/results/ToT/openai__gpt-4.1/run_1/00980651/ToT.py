import cadquery as cq

# Hexagon parameters
side_length = 1.47802
hex_height = 0.5

# Cylinder parameters
diameter = 1.2
cyl_radius = diameter / 2
cyl_height = 0.25  # half of hex_height

# Create hexagon
hexagon = (
    cq.Workplane("XY")
    .polygon(6, side_length)
    .extrude(hex_height)
)

# Create cylinder and place it on top of hexagon
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_radius)
    .extrude(cyl_height)
    .translate((0, 0, hex_height))
)

# Combine hexagon and cylinder
result = hexagon.union(cylinder)

# Export as STL
result.val().exportStl("ToT.stl")