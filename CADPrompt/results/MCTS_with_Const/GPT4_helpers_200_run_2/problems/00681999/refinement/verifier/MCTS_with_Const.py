import cadquery as cq
width = 0.75
height = 0.5
depth = 0.25
cutout_size = 0.25
# Create the base rectangle and extrude
base = cq.Workplane('XY').rect(width, height).extrude(depth)
# The square cutout's center x is 0 (centered horizontally)
# Its top edge must be aligned with the center of the rectangle's top edge (i.e., y = +height/2)
# So the center of the cutout is at y = (height/2) - (cutout_size/2)
cutout_center_x = 0
cutout_center_y = (height/2) - (cutout_size/2)
cutout = cq.Workplane('XY').center(cutout_center_x, cutout_center_y).rect(cutout_size, cutout_size).extrude(depth)
# Subtract the cutout from the base
result = base.cut(cutout)
result.val().exportStl("MCTS_with_Const.stl")
