import cadquery as cq
width = 0.75
height = 0.5
depth = 0.25
cutout_size = 0.25
# Create base rectangle
base = cq.Workplane('XY').rect(width, height).extrude(depth)
# Position the square cutout: its top edge aligns with center of top edge of base
cutout_center_x = 0
cutout_top_y = height / 2
cutout_center_y = cutout_top_y - cutout_size / 2
cutout = cq.Workplane('XY').center(cutout_center_x, cutout_center_y).rect(cutout_size, cutout_size).extrude(depth)
# Subtract cutout from base
result = base.cut(cutout)
result.val().exportStl("MCTS_with_Const.stl")