import cadquery as cq
outer_diameter = 1.5
height = 0.26068
reduction = 0.013033
inner_diameter = outer_diameter - 2 * reduction
result = cq.Workplane('XZ').circle(outer_diameter / 2).extrude(height)
result = result.faces('>Y').workplane().circle(inner_diameter / 2).cutThruAll()
result.val().exportStl("MCTS_with_Const.stl")