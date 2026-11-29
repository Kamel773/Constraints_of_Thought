import cadquery as cq

# Parameters
hex_side = 1.47802
hex_height = 0.5
cyl_dia = 1.2
cyl_height = 0.25

# 1. Create hexagon profile
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_side / (3**0.5))  # side = radius * sqrt(3) / 2 => radius = 2*side/sqrt(3)
    .extrude(hex_height)
)

# 2. Create cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_dia / 2)
    .extrude(cyl_height)
)

# 3. Position cylinder on top of hexagon
cylinder = cylinder.translate((0, 0, hex_height))

# 4. Combine both solids
assembly = hexagon.union(cylinder)

# 5. Export
assembly.val().exportStl("CoT_RS.stl")