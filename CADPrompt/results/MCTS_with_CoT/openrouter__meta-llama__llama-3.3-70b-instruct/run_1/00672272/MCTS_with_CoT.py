import cadquery as cq
# Sketch a long rectangle with a length of 0.647727 units and a width of 0.051136 units.
result = cq.Workplane('XY').rect(0.647727, 0.051136)
# Extrude the long rectangle to a height of 0.025568 units.
result = result.extrude(0.025568)
# Sketch two small squares, each with a side length of 0.051136 units and 0.040483 units, on the center of the rectangle's shorter edges.
square1 = cq.Workplane('XY').rect(0.040483, 0.051136).extrude(0.008523)
square2 = cq.Workplane('XY').rect(0.040483, 0.051136).extrude(0.008523)
# Position these squares symmetrically on the center of the rectangle's shorter edges.
square1 = square1.translate((0.303682, 0, 0.012784))
square2 = square2.translate((-0.303682, 0, 0.012784))
# Combine the results.
result = result.union(square1).union(square2)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")