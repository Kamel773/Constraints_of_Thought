import cadquery as cq
length = 0.61135
width = 0.36026
height = 0.33843
result = cq.Workplane('XY').box(length, width, height, centered=(True, True, True))
center = result.val().Center()
assert abs(center.x) < 1e-9 and abs(center.y) < 1e-9 and abs(center.z) < 1e-9, 'Box is not centered at the origin.'
bounds = result.val().BoundingBox()
assert abs(bounds.xmax - bounds.xmin - length) < 1e-6, 'Length does not match.'
assert abs(bounds.ymax - bounds.ymin - width) < 1e-6, 'Width does not match.'
assert abs(bounds.zmax - bounds.zmin - height) < 1e-6, 'Height does not match.'
result.val().exportStl("MCTS_with_CoT.stl")