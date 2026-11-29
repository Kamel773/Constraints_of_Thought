import cadquery as cq
import math

# PARAMETERS
cyl_dia = 0.02262
cyl_rad = cyl_dia / 2
cyl_height = 0.75
hole_dia = 0.015476
hole_rad = hole_dia / 2

# Hole edge distances (from nearest edge)
hole1_edge_dist = 0.004167  # Top hole (from top edge)
hole2_edge_dist = 0.123228  # Bottom hole 1 (from bottom edge)
hole3_edge_dist = 0.06399   # Bottom hole 2 (from bottom edge)

# Z positions of holes (from cylinder center)
z_hole1 = (cyl_height/2) - hole1_edge_dist  # near top edge
z_hole2 = -(cyl_height/2) + hole2_edge_dist  # near bottom edge
z_hole3 = -(cyl_height/2) + hole3_edge_dist  # near bottom edge

# Angular positions (degrees)
hole1_angle = 0        # top hole
hole2_angle = 120      # first bottom hole
hole3_angle = 240      # second bottom hole

# Place holes on the cylinder surface (centered on perimeter)
hole_angles = [hole1_angle, hole2_angle, hole3_angle]
hole_zs = [z_hole1, z_hole2, z_hole3]

# Build cylinder
tube = cq.Workplane("XY").circle(cyl_rad).extrude(cyl_height, both=False)

# Add holes
result = tube
for angle_deg, z in zip(hole_angles, hole_zs):
    angle_rad = math.radians(angle_deg)
    x = (cyl_rad - 1e-7) * math.cos(angle_rad)
    y = (cyl_rad - 1e-7) * math.sin(angle_rad)
    # Hole axis is radial from cylinder axis, perpendicular to Z
    axis = (math.cos(angle_rad), math.sin(angle_rad), 0)
    # Workplane at (x, y, z), normal to hole axis
    wp = result.workplane(offset=z).transformed(rotate=(0, 0, angle_deg)).center(x, y)
    result = wp.hole(hole_dia)

# Rotate so cylinder axis is along X, then translate so one end is at Z=0
result = result.rotate((0,0,0), (0,1,0), 90)
result = result.translate((cyl_height/2, 0, 0))

result.val().exportStl("MCTS_with_Const.stl")
