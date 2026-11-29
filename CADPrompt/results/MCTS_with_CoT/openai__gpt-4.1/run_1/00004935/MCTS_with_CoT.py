import cadquery as cq
base_diameter = 1.5
base_height = 0.114796
top_diameter = 1.17857
top_height = 0.306123
base_cylinder = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)
top_cylinder = cq.Workplane('XY').circle(top_diameter / 2).extrude(top_height).translate((0, 0, base_height))
result = base_cylinder.union(top_cylinder)
result.val().exportStl("MCTS_with_CoT.stl")