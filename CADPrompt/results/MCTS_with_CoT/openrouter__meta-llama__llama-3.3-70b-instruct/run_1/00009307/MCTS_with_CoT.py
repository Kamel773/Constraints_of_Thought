import cadquery as cq

table_surface = cq.Workplane('XY').rect(1.5, 0.32143).extrude(0.064286)
leg = cq.Workplane('XY').rect(0.064286, 0.32143).extrude(0.064286)
leg1 = leg.translate((1.5 / 3 - 0.064286/ 2, 0.32143/ 2 - 0.064286 / 2, 0))
leg2 = leg.translate((2 * 1.5 / 3 - 0.064286/ 2, 0.32143/ 2 - 0.064286 / 2, 0))
result = table_surface.union(leg1).union(leg2)
result = result.faces('>>Z').fillet(0.01)
result.val().exportStl("MCTS_with_CoT.stl")