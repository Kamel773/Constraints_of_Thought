import cadquery as cq

# Cylinder parameters
cyl_dia = 0.02262
cyl_height = 0.75

# Hole parameters
hole_dia = 0.015476

# Distances from edges for hole placements
# Hole 1: near top, distance from top edge
hole1_from_top = 0.004167
# Hole 2: near bottom, farther from edge
hole2_from_bottom = 0.123228
# Hole 3: near bottom, closer to edge
hole3_from_bottom = 0.06399

# Compute Z positions for holes (cylinder base at Z=0, top at Z=cyl_height)
hole1_z = cyl_height - hole1_from_top  # Near top
hole2_z = hole2_from_bottom           # Near bottom, farther
hole3_z = hole3_from_bottom           # Near bottom, closer

# All holes go through the cylinder perpendicular to Z axis (i.e., along X axis)
# For clarity, orient all holes along X, at Y=0

# Create base cylinder
result = cq.Workplane("XY").circle(cyl_dia/2).extrude(cyl_height)

# Hole 1: near the top
result = result.faces("<Z").workplane(offset=hole1_z).center(0, 0).hole(hole_dia, depth=cyl_dia*2)

# Hole 2: near the bottom, farther from edge
result = result.faces("<Z").workplane(offset=hole2_z).center(0, 0).hole(hole_dia, depth=cyl_dia*2)

# Hole 3: near the bottom, closer to edge
result = result.faces("<Z").workplane(offset=hole3_z).center(0, 0).hole(hole_dia, depth=cyl_dia*2)

# Optional: orient the cylinder so its axis is aligned as needed (e.g., rotate 90 deg about X for 'horizontal')
# For this, rotate so that cylinder is along Y, with base at origin
result = result.rotate((0,0,0), (1,0,0), 90)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
