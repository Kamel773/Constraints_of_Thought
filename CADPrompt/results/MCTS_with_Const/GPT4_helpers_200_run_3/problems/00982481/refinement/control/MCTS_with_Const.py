import cadquery as cq
# The checker reported two issues:
# 1. The upper extrusion is too tall (should be 0.252273, measured 0.593182)
# 2. The part is not a single solid (should be 1, measured 2)
# Both are real errors: the upper circle was not unioned but stacked, causing two solids and an excessive total height. Fix by using .circle() on the existing face, not a new workplane.

base_diameter = 0.681818
base_height = 0.681818
upper_diameter = 1.5
upper_height = 0.252273

# Create the base cylinder
result = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)
# On the top face, create the larger circle and extrude (unioned, not stacked)
result = result.faces('>Z').workplane().circle(upper_diameter / 2).extrude(upper_height)

result.val().exportStl("MCTS_with_Const.stl")
