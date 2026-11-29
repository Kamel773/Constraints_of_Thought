import cadquery as cq
base_diameter = 0.681818
base_height = 0.681818
upper_diameter = 1.5
upper_height = 0.252273
fillet_radius = 0.05
result = cq.Workplane("XY").circle(base_diameter/2).extrude(base_height)
result = result.faces("+Z").workplane().circle(upper_diameter/2).extrude(upper_height)
# Fillet the edge at the intersection between the two cylinders: the inner edge on +Z after first extrude
result = result.edges("<Z and (not |Z)").fillet(fillet_radius)
result.val().exportStl("MCTS_with_CoT.stl")