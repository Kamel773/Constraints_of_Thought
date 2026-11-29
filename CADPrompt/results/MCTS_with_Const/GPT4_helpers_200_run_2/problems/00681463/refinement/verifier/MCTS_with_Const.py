import cadquery as cq
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.001
wp = cq.Workplane('XY')
box = wp.box(length, width, height)
# Fillet only if fillet_radius is small enough to be valid for box size
result = box.edges('|X').fillet(fillet_radius)
result.val().exportStl("MCTS_with_Const.stl")