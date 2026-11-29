import cadquery as cq
hex_side = 0.61859
hex_height = 0.214286
shaft_diameter = 0.321427
shaft_height = 0.75025
result = cq.Workplane('XY').polygon(6, 2 * hex_side / (3 ** 0.5)).extrude(hex_height)
top_face = result.faces('>Z').workplane()
result = result.union(top_face.circle(shaft_diameter / 2).extrude(shaft_height))
result.val().exportStl("MCTS_with_CoT.stl")