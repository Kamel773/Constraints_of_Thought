import cadquery as cq
import math
# Main cylinder parameters
cyl_diameter = 1.5
cyl_height = 0.375
# Central hole parameters
central_hole_diameter = 0.1875
# Small holes parameters
small_hole_diameter = 0.1125
small_hole_offset = 0.24375
# Create main cylinder
result = cq.Workplane('XY').circle(cyl_diameter/2).extrude(cyl_height)
# Cut central hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(central_hole_diameter, depth=cyl_height)
# Positions for 3 small holes in triangular formation
angles_deg = [0, 120, 240]
for angle in angles_deg:
    angle_rad = math.radians(angle)
    x = small_hole_offset * math.cos(angle_rad)
    y = small_hole_offset * math.sin(angle_rad)
    result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(x, y)]).hole(small_hole_diameter, depth=cyl_height)
result.val().exportStl("MCTS_with_Const.stl")