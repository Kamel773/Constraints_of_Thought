import cadquery as cq
base_diameter = 0.38527
base_height = 0.256849
second_diameter = 0.256849
second_height = 0.493151
base_cyl = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)
second_cyl = cq.Workplane("XY").circle(second_diameter / 2).extrude(second_height).translate((0, 0, -second_height))
combined = base_cyl.union(second_cyl)
solid = combined.val()
assert solid.isValid(), "Combined solid has geometry issues."
solid.exportStl("MCTS_with_CoT.stl")