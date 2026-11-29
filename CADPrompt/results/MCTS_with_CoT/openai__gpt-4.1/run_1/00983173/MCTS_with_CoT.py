import cadquery as cq

# Dimensions in inches
square_size = 1.3125
square_thickness = 0.0625
hole_diameter = 0.05
hole_offset = (square_size / 2) - 0.1  # place holes 0.1" from each edge
outer_cyl_dia = 1.0
inner_cyl_dia = 0.9375
cyl_height = 0.6875
z_translate = 0.03125

# Create square base
base = (
    cq.Workplane("XY")
    .rect(square_size, square_size, centered=True)
    .extrude(square_thickness)
)

# Add four holes near the corners
hole_positions = [
    ( hole_offset,  hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset),
    ( hole_offset, -hole_offset)
]
base_with_holes = base
for x, y in hole_positions:
    base_with_holes = base_with_holes.faces("<Z").workplane().pushPoints([(x, y)]).hole(hole_diameter)

# Create hollow cylinder (tube)
tube_outer = (
    cq.Workplane("XY")
    .circle(outer_cyl_dia/2)
    .circle(inner_cyl_dia/2)
    .extrude(cyl_height)
)

# Position the tube so it extends through the base. The base is at z=0..0.0625, so start tube at z=-(cyl_height-square_thickness)/2
# so it's centered through the base thickness as much as possible
tube_z = (square_thickness - cyl_height) / 2
assembly = base_with_holes.union(tube_outer.translate((0, 0, tube_z)))

# Translate the whole assembly in Z
final = assembly.translate((0, 0, z_translate))

final.val().exportStl("MCTS_with_CoT.stl")