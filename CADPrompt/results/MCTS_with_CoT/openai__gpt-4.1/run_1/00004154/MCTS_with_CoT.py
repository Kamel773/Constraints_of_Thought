import cadquery as cq
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08
box = cq.Workplane('XY').box(length, width, height)
vertical_edges = box.edges('|Z')
filleted = vertical_edges.fillet(fillet_radius)
translated = filleted.translate((0, 0, height / 2))
translated.val().exportStl("MCTS_with_CoT.stl")