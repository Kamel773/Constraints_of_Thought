import cadquery as cq
length = 1.5
width = 0.83721
height = 0.07849
# Center the base of the prism on the origin in the XY plane, so the bottom face is at Z=0 and the center of the base is at (0,0,0)
result = cq.Workplane('XY').center(0, 0).box(length, width, height, centered=(True, True, False))
result = result.translate((0, 0, height/2))
result.val().exportStl("MCTS_with_Const.stl")
