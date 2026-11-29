import cadquery as cq

# Dimensions (in inches)
square_side = 1.3125
square_thickness = 0.0625
hole_dia = 0.05
corner_offset = 0.125  # distance from each edge to hole center
cyl_outer_dia = 1.0
cyl_inner_dia = 0.9375
cyl_height = 0.6875
z_translate = 0.03125

# Create square base
offset = (square_side / 2) - corner_offset
square = (
    cq.Workplane("XY")
    .rect(square_side, square_side)
    .extrude(square_thickness)
)

# Positions for holes near corners
hole_centers = [
    ( offset,  offset),
    (-offset,  offset),
    (-offset, -offset),
    ( offset, -offset),
]

# Drill holes
base_with_holes = (
    square.faces("+Z")
    .workplane()
    .pushPoints(hole_centers)
    .hole(hole_dia)
)

# Create hollow cylinder
tube = (
    cq.Workplane("XY")
    .circle(cyl_outer_dia / 2)
    .circle(cyl_inner_dia / 2)
    .extrude(cyl_height)
)

# Position tube so it is centered on square, extends through and above
# The tube should start at Z=0 (base of square); the square is much thinner than the tube
assembly = base_with_holes.union(tube)

# Translate the entire assembly upward
result = assembly.translate((0, 0, z_translate))

result.val().exportStl("MCTS_with_Const.stl")