import cadquery as cq

# Hexagon parameters
hex_side = 1.47802
hex_height = 0.5

# Cylinder parameters
yl_diameter = 1.2
cyl_radius = yl_diameter / 2
cyl_height = 0.25  # Given as 0.25 units, which is half the hex height

# Create hexagon base
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_side / (3 ** 0.5))  # side length to circumscribed radius
    .extrude(hex_height)
)

# Create cylinder and move it on top of the hexagon
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_radius)
    .extrude(cyl_height)
    .translate((0, 0, hex_height))
)

# Combine
result = hexagon.union(cylinder)

# Export
result.val().exportStl("CoT.stl")
