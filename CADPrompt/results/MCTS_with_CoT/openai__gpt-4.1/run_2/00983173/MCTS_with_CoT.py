import cadquery as cq

# Dimensions (in inches)
square_size = 1.3125
base_thickness = 0.0625
hole_diameter = 0.05
hole_offset = 0.125  # distance from each edge to hole center
cyl_outer_diam = 1.0
cyl_inner_diam = 0.9375
cyl_height = 0.6875
z_translate = 0.03125

# Create square base
base = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(base_thickness)
)

# Positions for holes near corners
hole_positions = [
    ( square_size / 2 - hole_offset,  square_size / 2 - hole_offset),
    ( square_size / 2 - hole_offset, -square_size / 2 + hole_offset),
    (-square_size / 2 + hole_offset,  square_size / 2 - hole_offset),
    (-square_size / 2 + hole_offset, -square_size / 2 + hole_offset)
]

# Drill four holes
base_with_holes = base.faces("<Z").workplane()
for (x, y) in hole_positions:
    base_with_holes = base_with_holes.pushPoints([(x, y)])
base_with_holes = base_with_holes.hole(hole_diameter, base_thickness)

# Create hollow cylinder (tube)
tube = (
    cq.Workplane("XY")
    .circle(cyl_outer_diam / 2)
    .circle(cyl_inner_diam / 2)
    .extrude(cyl_height)
)

# Position the tube so it is centered on the square and extends through the base
# The base top is at z = base_thickness, so place the tube so its bottom is at z = 0
# Thus, the tube will extend above and below the base equally (if needed)
# But per description: "intersects the square in the middle and extends through it"
# So, center the tube such that part of it is below and part above the base
# Place tube so its bottom is at z = 0
assembly = base_with_holes.union(
    tube.translate((0, 0, 0))
)

# Translate the whole assembly in Z by z_translate
final_part = assembly.translate((0, 0, z_translate))

final_part.val().exportStl("MCTS_with_CoT.stl")