import cadquery as cq
length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875
wp = cq.Workplane('XY').rect(length, width).extrude(height)
rect_edges = wp.edges('|Y').filter(lambda e: abs(e.val().Center().y - (width / 2)) < 1e-7)
wp = rect_edges.fillet(fillet_radius)
wp.val().exportStl("MCTS_with_CoT.stl")