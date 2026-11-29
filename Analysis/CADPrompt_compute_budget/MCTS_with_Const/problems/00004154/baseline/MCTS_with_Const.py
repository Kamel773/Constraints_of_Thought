import cadquery as cq
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08
result = cq.Workplane("XY").box(length, width, height)
vertical_edges = result.edges("<Z or >Z")
vertical_edges = vertical_edges.filter(lambda e: cq.Vector(0,0,1).cross(e.tangentAt(0.5)).Length > 0.99)
result = vertical_edges.fillet(fillet_radius)
result = result.translate((0, 0, height/2))
result.val().exportStl("MCTS_with_Const.stl")