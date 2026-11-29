import cadquery as cq
import math
# Parameters
hex_side = 1.50001
hex_height = 0.409382
square_side = 0.867904
square_height = 0.272921
square_rotation_deg = 45
# Calculate hex radius (distance from center to vertex)
hex_radius = hex_side
# Create hexagon base
result = cq.Workplane('XY').polygon(6, hex_radius).extrude(hex_height)
# Create the rotated square on top, fuse in same solid
result = result.faces('>Z').workplane(centerOption='CenterOfMass').rect(square_side, square_side).rotate((0,0,0), (0,0,1), square_rotation_deg).extrude(square_height)
# Export result
result.val().exportStl("MCTS_with_Const.stl")
