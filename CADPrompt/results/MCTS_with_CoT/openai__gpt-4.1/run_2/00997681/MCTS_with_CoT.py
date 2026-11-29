import cadquery as cq
length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875
wp = cq.Workplane("XY")
rect = wp.rect(length, width)
vertices = rect.vertices().vals()
max_y = max(v.toTuple()[1] for v in vertices)
rect = rect.vertices("<Y == %.6f" % max_y).fillet(fillet_radius)
result = rect.extrude(height)
result.val().exportStl("MCTS_with_CoT.stl")