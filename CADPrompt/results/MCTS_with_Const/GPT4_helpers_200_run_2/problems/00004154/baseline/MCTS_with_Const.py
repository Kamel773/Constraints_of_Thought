import cadquery as cq
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08
box = cq.Workplane('XY').box(length, width, height)
box = box.edges('|Z and (>Y or <Y) and (>X or <X)').fillet(fillet_radius)
box = box.translate((0, 0, height / 2))
result = box
result.val().exportStl("MCTS_with_Const.stl")