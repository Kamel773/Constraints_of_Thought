import cadquery as cq

# Cylinder parameters
cyl_dia = 0.02262
cyl_rad = cyl_dia / 2
cyl_height = 0.75

# Hole parameters
hole_dia = 0.015476
hole_rad = hole_dia / 2

# Hole edge distances (from nearest edge)
# Top hole: from top edge (z=max)
hole1_edge_dist = 0.004167
# Bottom holes: from bottom edge (z=min)
hole2_edge_dist = 0.123228
hole3_edge_dist = 0.06399

# Z positions of holes
z_top = (cyl_height / 2) - hole1_edge_dist
z_bot1 = -(cyl_height / 2) + hole2_edge_dist
z_bot2 = -(cyl_height / 2) + hole3_edge_dist

# Arrange holes around perimeter, evenly spaced
import math
hole_angles = [0, 120, 240]  # degrees

result = cq.Workplane("XY").circle(cyl_rad).extrude(cyl_height)

# Top hole (near top edge)
result = result.faces(">Z").workplane(offset=-hole1_edge_dist).polarArray(cyl_rad - 1e-5, 0, 0, 1).hole(hole_dia)

# Bottom two holes (near bottom edge)
# Place holes at 120 and 240 degrees
for z, angle in zip([z_bot1, z_bot2], [120, 240]):
    x = (cyl_rad - 1e-5) * math.cos(math.radians(angle))
    y = (cyl_rad - 1e-5) * math.sin(math.radians(angle))
    result = result.faces("<Z").workplane(offset=abs(z + cyl_height/2)).center(x, y).hole(hole_dia)

# Orientation: rotate to lay cylinder on its side (X axis), then translate so bottom is at Z=0
result = result.rotate((0,0,0), (1,0,0), 90)
result = result.translate((0, cyl_height/2, 0))

result.val().exportStl("MCTS_with_Const.stl")