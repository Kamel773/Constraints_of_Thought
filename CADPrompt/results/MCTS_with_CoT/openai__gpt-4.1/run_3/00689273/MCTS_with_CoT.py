import cadquery as cq

# Cylinder parameters
cyl_dia = 0.651607
cyl_height = 0.325804

# Mouthpiece (rectangular block) parameters
mp_width = 0.201998  # along X
mp_height = 0.065161  # along Z (vertical)
mp_length = 0.839006  # along Y (extrudes from cylinder)

# Build main cylinder
result = cq.Workplane('XY').circle(cyl_dia/2).extrude(cyl_height)

# Position mouthpiece on top, centered in X, slightly raised, extruding forward from cylinder
# The mouthpiece should be centered in X, and its bottom face just above the top of the cylinder, with a small margin
top_z = cyl_height
mp_raise = 0.02 * mp_height  # a small margin above cylinder
mp_z = top_z + mp_height/2 + mp_raise
# Center mouthpiece in X, position in Y so its back edge is flush with cylinder surface, extrude forward
mp_y = (cyl_dia/2) + (mp_length/2)

mouthpiece = (
    cq.Workplane('XY')
    .center(0, mp_y)
    .workplane(offset=mp_z)
    .box(mp_width, mp_length, mp_height, centered=(True, True, True))
)

result = result.union(mouthpiece)

# Air passage: a circular hole through the cylinder near the base of mouthpiece
# Place hole just below the mouthpiece, horizontally, along the Y axis
hole_dia = 0.2 * cyl_dia  # typical air passage size
hole_offset_z = top_z - mp_height - 0.05 * cyl_height  # just below mouthpiece
hole_offset_y = 0  # through center in Y

result = result.faces('>Z').workplane(offset=hole_offset_z - top_z).center(0, hole_offset_y).hole(hole_dia)

result.val().exportStl("MCTS_with_CoT.stl")