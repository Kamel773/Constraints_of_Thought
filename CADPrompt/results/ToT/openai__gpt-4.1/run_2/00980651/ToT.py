import cadquery as cq

# Parameters
hex_side = 1.47802
hex_height = 0.5
cyl_diameter = 1.2
cyl_height = 0.25

# Create hexagon (regular polygon with 6 sides)
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_side / (3 ** 0.5))  # Calculate circumscribed diameter from side length
    .extrude(hex_height)
)

# Create cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Place cylinder on top of hexagon
assembly = hexagon.union(
    cylinder.translate((0, 0, hex_height))
)

# Export to STL
assembly.val().exportStl("ToT.stl")