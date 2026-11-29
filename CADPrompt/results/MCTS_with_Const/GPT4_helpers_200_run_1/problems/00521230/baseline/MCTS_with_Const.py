import cadquery as cq
import math

# Cylinder parameters
cyl_diameter = 0.02262
cyl_height = 0.75
cyl_radius = cyl_diameter / 2

# Hole parameters
hole_diameter = 0.015476
hole_radius = hole_diameter / 2

# Edge offsets for holes
# Distances from respective edges to hole axis
# Top hole: 0.004167 units from top
# Bottom holes: 0.123228 and 0.06399 units from bottom

top_offset = 0.004167  # from top face
top_hole_z = (cyl_height / 2) - top_offset

bottom_offset_1 = 0.123228  # from bottom face
bottom_offset_2 = 0.06399   # from bottom face

bottom_hole1_z = -(cyl_height / 2) + bottom_offset_1
bottom_hole2_z = -(cyl_height / 2) + bottom_offset_2

# Arrange holes radially
hole_angle_1 = 0
hole_angle_2 = 120
hole_angle_3 = 240

# Place all holes at the same radial distance from the axis, near the cylinder wall
hole_radial_pos = cyl_radius - hole_radius - 0.001  # 0.001 units from the outer wall

# Start with cylinder
result = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Top hole position (near top face)
top_hole_x = hole_radial_pos * math.cos(math.radians(hole_angle_1))
top_hole_y = hole_radial_pos * math.sin(math.radians(hole_angle_1))
result = result.faces(">Z").workplane(origin=(0,0,top_hole_z - cyl_height/2)).center(top_hole_x, top_hole_y).hole(hole_diameter)

# Bottom holes positions (near bottom face), at 120 and 240 degrees
bottom1_x = hole_radial_pos * math.cos(math.radians(hole_angle_2))
bottom1_y = hole_radial_pos * math.sin(math.radians(hole_angle_2))
result = result.faces("<Z").workplane(origin=(0,0,bottom_hole1_z + cyl_height/2)).center(bottom1_x, bottom1_y).hole(hole_diameter)

bottom2_x = hole_radial_pos * math.cos(math.radians(hole_angle_3))
bottom2_y = hole_radial_pos * math.sin(math.radians(hole_angle_3))
result = result.faces("<Z").workplane(origin=(0,0,bottom_hole2_z + cyl_height/2)).center(bottom2_x, bottom2_y).hole(hole_diameter)

# Rotate and translate for proper orientation (for example: rotate so cylinder stands on Y axis)
result = result.rotate((0,0,0), (1,0,0), 90)

result.val().exportStl("MCTS_with_Const.stl")