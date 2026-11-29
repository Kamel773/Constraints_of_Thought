import cadquery as cq
wp = cq.Workplane('XY')
L_shape = wp.rect(0.75, 0.015).extrude(0.3)
L_shape_extension = wp.rect(0.15, 0.015).translate((0, -0.015)).extrude(0.3)
L_shape = L_shape.union(L_shape_extension)
result = L_shape
result.val().exportStl("MCTS_with_CoT.stl")