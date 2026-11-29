import cadquery as cq

circle_diam = 0.358436
rect_length = 0.192347
rect_width = 0.592709
rect_height = rect_width * 7
rect_overlap = 0.02193
extrude_depth = 0.029536
hole_diam = 0.052367
hole_edge_dist = 0.048552

sk = cq.Workplane('XY')
sk = sk.circle(circle_diam / 2)
rect_bottom_y = (circle_diam / 2) - rect_overlap
rect_center_y = rect_bottom_y + (rect_height / 2)
sk = sk.moveTo(0, rect_center_y).rect(rect_width, rect_height)
hole_center_y = rect_bottom_y + rect_height - hole_edge_dist
sk = sk.moveTo(0, hole_center_y).circle(hole_diam / 2)
result = sk.extrude(extrude_depth)
# The 'hole' method does NOT take 'offset' parameter. Instead, we need to place the workplane at the desired location.
# Place workplane on >Z face, then move to the correct (x, y) point, then call 'hole'.
result = result.faces('>Z').workplane(centerOption='CenterOfMass').moveTo(0, hole_center_y - rect_center_y).hole(hole_diam, depth=0.1)
result.val().exportStl("MCTS_with_Const.stl")