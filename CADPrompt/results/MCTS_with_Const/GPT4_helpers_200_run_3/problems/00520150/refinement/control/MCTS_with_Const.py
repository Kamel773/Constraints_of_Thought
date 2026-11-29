import cadquery as cq
length = 0.75
width = 0.75
height = 0.1875
thickness = 0.25
horizontal_arm = cq.Workplane('XY').rect(length, thickness).extrude(height)
vertical_arm = cq.Workplane('XY').rect(thickness, width).extrude(height)
vertical_arm = vertical_arm.translate(((length - thickness)/2, (width - thickness)/2, 0))
l_shape_3d = horizontal_arm.union(vertical_arm)
result = l_shape_3d
result.val().exportStl("MCTS_with_Const.stl")