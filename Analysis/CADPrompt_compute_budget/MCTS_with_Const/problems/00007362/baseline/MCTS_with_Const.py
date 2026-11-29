import cadquery as cq
# Create a rectangular prism (box) centered at the origin
length = 0.75
width = 0.06429
height = 0.03929
result = cq.Workplane('XY').box(length, width, height, centered=(True, True, True))
# Export the solid to STL
result.val().exportStl('MCTS_with_Const.stl')