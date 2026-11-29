import cadquery as cq
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = width / 2.1
box = cq.Workplane('XY').box(length, width, height)
# Select only the side edges, avoid edges where filleting is impossible (e.g. with very short faces or where radius is too large)
# For a thin box, only fillet the vertical edges (along Z)
edges_to_fillet = box.edges('|Z')
result = edges_to_fillet.fillet(fillet_radius)
result.val().exportStl('MCTS_with_Const.stl')