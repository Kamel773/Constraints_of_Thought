import cadquery as cq
base_length = 0.150756
height = 1.5
extrude_height = 0.188445
fillet_radius = 0.02
p1 = (-base_length / 2, 0)
p2 = (base_length / 2, 0)
p3 = (0, height)
triangle = cq.Workplane('XY').polyline([p1, p2, p3, p1]).close()
solid = triangle.extrude(extrude_height)
result = solid.edges('|Z').fillet(fillet_radius)
result.val().exportStl("MCTS_with_CoT.stl")