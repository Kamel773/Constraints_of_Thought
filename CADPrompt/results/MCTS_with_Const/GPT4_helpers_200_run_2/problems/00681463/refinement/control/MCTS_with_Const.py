import cadquery as cq
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855
wp = cq.Workplane('XY')
box = wp.box(length, width, height)
min_dim = min(length, width, height) / 2.0
if fillet_radius < min_dim:
    edges = box.edges('|X')
    result = edges.fillet(fillet_radius)
else:
    result = box
result.val().exportStl('MCTS_with_Const.stl')