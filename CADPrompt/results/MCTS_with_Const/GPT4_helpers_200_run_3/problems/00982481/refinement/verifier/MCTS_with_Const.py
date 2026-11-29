import cadquery as cq
base_diameter = 0.681818
base_height = 0.681818
upper_diameter = 1.5
upper_height = 0.252273
result = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)
result = result.faces('>Z').workplane().circle(upper_diameter / 2).extrude(upper_height)
result.val().exportStl("MCTS_with_Const.stl")