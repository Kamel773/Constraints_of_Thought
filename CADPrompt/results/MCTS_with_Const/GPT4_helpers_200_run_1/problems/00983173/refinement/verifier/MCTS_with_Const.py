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
half = square_size / 2
positions = [
    (half - hole_offset, half - hole_offset),
    (-(half - hole_offset), half - hole_offset),
    (-(half - hole_offset), -(half - hole_offset)),
    (half - hole_offset, -(half - hole_offset))
]

# 3. Add holes (from top face, through square thickness)
base_with_holes = (
    base.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints(positions)
    .hole(hole_diameter, depth=square_thickness)
)

# 4. Create hollow cylinder (centered on XY, base at Z=0)
cyl = (
    cq.Workplane("XY")
    .circle(cyl_outer_dia / 2)
    .circle(cyl_inner_dia / 2)
    .extrude(cyl_height)
)

# 5. Position cylinder so its base aligns with Z=0 (already aligned),
#    so the base and cylinder overlap in Z=0..0.0625, with most of the cylinder above the square

# 6. Combine cylinder and square base with holes
assembly = base_with_holes.union(cyl)

# 7. Translate the entire assembly in Z by z_translate
result = assembly.translate((0, 0, z_translate))

# 8. Export STL
result.val().exportStl("MCTS_with_Const.stl")
