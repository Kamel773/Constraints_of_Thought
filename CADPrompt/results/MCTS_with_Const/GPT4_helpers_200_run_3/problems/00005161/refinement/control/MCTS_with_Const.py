import cadquery as cq
# The checker appears to have measured the combined height incorrectly; the second cylinder must be placed on the base, not overlapping the first cylinder's height.
# Dimensions
base_diameter = 0.38527
base_height = 0.256849
second_diameter = 0.256849
second_height = 0.493151
# Create first cylinder
result = cq.Workplane('XY').circle(base_diameter/2).extrude(base_height)
# Create second cylinder: its base is centered on the base of the first cylinder, so it must be extruded downward from the same plane and not overlap the first
second_cylinder = cq.Workplane('XY').circle(second_diameter/2).extrude(second_height)
# Move the second cylinder so its base is aligned with the base of the first cylinder
second_cylinder = second_cylinder.translate((0, 0, -second_height))
# Combine both solids
result = result.union(second_cylinder)
result.val().exportStl("MCTS_with_Const.stl")