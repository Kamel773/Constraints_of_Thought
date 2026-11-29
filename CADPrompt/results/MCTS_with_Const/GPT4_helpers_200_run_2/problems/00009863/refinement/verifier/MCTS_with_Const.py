import cadquery as cq
length = 1.5
width = 0.83721
height = 0.07849
# Create the box with its base centered on the origin in the XY plane
# By default, cq.Workplane('XY').box(...) centers the box on the origin in all axes.
# To ensure the base is centered on the origin in the XY plane, with the bottom at z=0:
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))
result = result.translate((0, 0, height/2))
result.val().exportStl("MCTS_with_Const.stl")
