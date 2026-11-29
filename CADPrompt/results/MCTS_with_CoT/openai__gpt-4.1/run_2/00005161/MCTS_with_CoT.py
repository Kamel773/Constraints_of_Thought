import cadquery as cq
# Create the first cylinder (base)
base_diameter = 0.38527
base_height = 0.256849
base_cyl = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)
# Create the second, taller cylinder, centered on the base of the first
second_diameter = 0.256849
second_height = 0.493151
second_cyl = cq.Workplane('XY').circle(second_diameter / 2).extrude(second_height)
# Combine the two cylinders into one solid
result = base_cyl.union(second_cyl)
result.val().exportStl("MCTS_with_CoT.stl")