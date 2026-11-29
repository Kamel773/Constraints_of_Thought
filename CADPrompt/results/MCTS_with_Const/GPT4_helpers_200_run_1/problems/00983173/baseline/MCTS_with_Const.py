import cadquery as cq

# Dimensions (in inches)
square_size = 1.3125
square_thickness = 0.0625
hole_diameter = 0.05
hole_offset = 0.125  # distance from edge to hole center

cyl_outer_dia = 1.0
cyl_inner_dia = 0.9375
cyl_height = 0.6875

z_translate = 0.03125

# 1. Create the square base
base = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(square_thickness)
)

# 2. Hole positions (near corners)
hole_r = hole_diameter / 2
half = square_size / 2
positions = [
    (half - hole_offset, half - hole_offset),
    (-(half - hole_offset), half - hole_offset),
    (-(half - hole_offset), -(half - hole_offset)),
    (half - hole_offset, -(half - hole_offset))
]

# 3. Add holes
base = base.faces("+Z").workplane()
for x, y in positions:
    base = base.pushPoints([(x, y)]).hole(hole_diameter)

# 4. Create hollow cylinder
cyl = (
    cq.Workplane("XY")
    .circle(cyl_outer_dia / 2)
    .circle(cyl_inner_dia / 2)
    .extrude(cyl_height)
)

# 5. Position cylinder so it passes through the square, centered
# The base is at Z=0 to Z=square_thickness, center at Z=square_thickness/2
# The cylinder should be centered at the square (XY), and extend both above and below
# Place cylinder so its base aligns with Z=0

# 6. Combine cylinder and base
assembly = base.union(cyl)

# 7. Apply Z translation
result = assembly.translate((0, 0, z_translate))

# 8. Export STL
result.val().exportStl("MCTS_with_Const.stl")
