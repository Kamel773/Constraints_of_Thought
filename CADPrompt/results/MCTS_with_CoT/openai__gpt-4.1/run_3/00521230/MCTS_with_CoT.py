import cadquery as cq

# Parameters
cyl_dia = 0.02262
cyl_height = 0.75
hole_dia = 0.015476

# Distances from respective edges for holes
hole_top_dist = 0.004167  # from top edge
hole_bot1_dist = 0.123228 # from bottom edge
hole_bot2_dist = 0.06399  # from bottom edge

# Calculate Z positions
z_top_face = cyl_height / 2
z_bot_face = -cyl_height / 2

hole_top_z = z_top_face - hole_top_dist
hole_bot1_z = z_bot_face + hole_bot1_dist
hole_bot2_z = z_bot_face + hole_bot2_dist

# Angular positions for holes (place top and one bottom opposite; one bottom at 90 deg)
hole_top_angle = 0
hole_bot1_angle = 0
hole_bot2_angle = 90

hole_radius = (cyl_dia - hole_dia) / 2 - 0.001  # Slight offset from edge

# Create main cylinder
result = cq.Workplane("XY").circle(cyl_dia/2).extrude(cyl_height)

# Make top hole
result = result.faces("<Z").workplane(origin=(0,0,hole_top_z - z_top_face)).polarArray(hole_radius, hole_top_angle, hole_top_angle, 1).hole(hole_dia)

# Make first bottom hole
result = result.faces(">Z").workplane(origin=(0,0,hole_bot1_z - z_bot_face)).polarArray(hole_radius, hole_bot1_angle, hole_bot1_angle, 1).hole(hole_dia)

# Make second bottom hole (90 degrees apart)
result = result.faces(">Z").workplane(origin=(0,0,hole_bot2_z - z_bot_face)).polarArray(hole_radius, hole_bot2_angle, hole_bot2_angle, 1).hole(hole_dia)

# Rotate and translate for proper orientation (optional, here rotate 90 deg about X)
result = result.rotate((0,0,0),(1,0,0),90)

result.val().exportStl("MCTS_with_CoT.stl")