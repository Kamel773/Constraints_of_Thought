import cadquery as cq

# Parameters
hex_side = 1.47802
hex_height = 0.5
cyl_dia = 1.2
cyl_height = 0.25

# 1. Create the hexagon base by defining a regular polygon and extruding
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_side / (3**0.5))  # Calculate distance across flats from side length
    .extrude(hex_height)
)

# 2. Create the cylinder to sit on top
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_dia / 2)
    .extrude(cyl_height)
)

# 3. Position the cylinder on top of the hexagon
# The cylinder base should sit at z = hex_height
assembly = hexagon.union(
    cylinder.translate((0, 0, hex_height))
)

# 4. Export the model
assembly.val().exportStl("CoT.stl")
