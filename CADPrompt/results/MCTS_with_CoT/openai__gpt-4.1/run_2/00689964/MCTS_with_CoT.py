import cadquery as cq
hex_side = 0.61859
hex_extrude = 0.214286
circle_diameter = 0.321427
shaft_extrude = 0.75025
result = cq.Workplane('XY').polygon(6, 2 * hex_side / (3 ** 0.5)).extrude(hex_extrude)
result = result.faces('>Z').workplane().circle(circle_diameter / 2).extrude(shaft_extrude)
result.val().exportStl('MCTS_with_CoT.stl')