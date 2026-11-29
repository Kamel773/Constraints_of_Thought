import cadquery as cq
# Create the base cylinder
base_diameter = 1.5
base_height = 0.114796
base_cyl = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)
# Create the top cylinder
small_diameter = 1.17857
small_height = 0.306123
top_cyl = cq.Workplane('XY').circle(small_diameter / 2).extrude(small_height).translate((0, 0, base_height))
# Combine the two cylinders
result = base_cyl.union(top_cyl)
result.val().exportStl("MCTS_with_CoT.stl")