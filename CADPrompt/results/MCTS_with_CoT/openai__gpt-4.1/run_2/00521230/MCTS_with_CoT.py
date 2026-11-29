import cadquery as cq

# Cylinder dimensions
cyl_dia = 0.02262
cyl_height = 0.75

# Hole dimensions
hole_dia = 0.015476

# Offsets from edges for holes (all along Z axis)
hole1_offset_top = 0.004167  # from top edge
hole2_offset_bottom = 0.123228  # from bottom edge
hole3_offset_bottom = 0.06399  # from bottom edge

# Build the main cylinder (centered at (0,0,0), base at Z=0, top at Z=+cyl_height)
result = cq.Workplane("XY").circle(cyl_dia/2).extrude(cyl_height)

# Hole 1: near the top
z1 = cyl_height - hole1_offset_top
result = result.faces("<Z").workplane(origin=(0,0,z1)).hole(hole_dia)

# Hole 2: near the bottom
z2 = hole2_offset_bottom
result = result.faces(">Z").workplane(origin=(0,0,z2)).hole(hole_dia)

# Hole 3: near the bottom, but closer to the center
z3 = hole3_offset_bottom
result = result.faces(">Z").workplane(origin=(0,0,z3)).hole(hole_dia)

# Final orientation: rotate so the cylinder lays along the X axis, centered about origin
result = result.rotate((0,0,0), (1,0,0), 90)

result.val().exportStl("MCTS_with_CoT.stl")