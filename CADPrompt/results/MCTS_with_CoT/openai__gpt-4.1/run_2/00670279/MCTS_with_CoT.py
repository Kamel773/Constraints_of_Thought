import cadquery as cq
outer_diameter = 1.5
height = 0.26068
reduction = 0.013033
inner_diameter = outer_diameter - 2 * reduction
result = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)
result = result.faces('>Z').workplane().hole(inner_diameter)
result = result.rotate((0, 0, 0), (1, 0, 0), 90)
result.val().exportStl("MCTS_with_CoT.stl")