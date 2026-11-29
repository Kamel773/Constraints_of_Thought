import cadquery as cq
length = 1.5
width = 0.83721
height = 0.07849
# The box's base should be centered on the origin in the XY plane. To achieve this, we build the box centered (True, True, True) and then translate it upwards by height/2 so its base is at z=0.
result = cq.Workplane('XY').box(length, width, height, centered=(True, True, True)).translate((0, 0, height/2))
result.val().exportStl("MCTS_with_Const.stl")
