import cadquery as cq
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.0019
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))
max_possible_fillet = min(width, height) / 2 - 1e-5
if fillet_radius > max_possible_fillet:
    fillet_radius = max_possible_fillet
result = result.edges("|X").fillet(fillet_radius)
result.val().exportStl("MCTS_with_Const.stl")