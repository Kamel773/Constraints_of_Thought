import cadquery as cq
L = 0.75
W = 0.28043
H = 0.02045
cut_L = 0.318403
cut_W = 0.157741
offset_W = 0.021963
result = cq.Workplane('XY').box(L, W, H)
cut_center_x = 0
cut_center_y = offset_W
cut_depth = H + 0.002
result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(cut_center_x, cut_center_y).rect(cut_L, cut_W).cutBlind(-cut_depth)
result = result.rotate((0,0,0), (1,0,0), -90)
bbox = result.val().BoundingBox()
dx = (bbox.xmax + bbox.xmin)/2
dy = (bbox.ymax + bbox.ymin)/2
dz = (bbox.zmax + bbox.zmin)/2
result = result.translate((-dx, -dy, -dz))
result.val().exportStl("MCTS_with_Const.stl")