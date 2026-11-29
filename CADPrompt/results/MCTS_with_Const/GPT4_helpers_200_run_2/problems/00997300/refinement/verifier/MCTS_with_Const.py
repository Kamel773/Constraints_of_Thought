import cadquery as cq
import math
# Create main cylinder
cyl_dia = 1.5
cyl_height = 0.375
center_hole_dia = 0.1875
small_hole_dia = 0.1125
small_hole_offset = 0.24375

# Base cylinder
result = cq.Workplane('XY').circle(cyl_dia/2).extrude(cyl_height)

# Central hole - ensure it goes through the entire height
result = result.faces('>Z').workplane().hole(center_hole_dia, depth=cyl_height)

# Three smaller holes in triangular pattern, through the entire part
angles_deg = [0, 120, 240]
hole_positions = [
    (small_hole_offset * math.cos(math.radians(a)), small_hole_offset * math.sin(math.radians(a)))
    for a in angles_deg
]
result = result.faces('>Z').workplane().pushPoints(hole_positions).hole(small_hole_dia, depth=cyl_height)

result.val().exportStl("MCTS_with_Const.stl")
