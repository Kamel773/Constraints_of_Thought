import cadquery as cq
box = cq.Workplane('XY').box(0.70588, 0.40809, 0.22059)
filleted = box.edges('|Z').fillet(0.08)
translated = filleted.translate((0, 0, 0.22059 / 2))
result = translated
result.val().exportStl("MCTS_with_Const.stl")