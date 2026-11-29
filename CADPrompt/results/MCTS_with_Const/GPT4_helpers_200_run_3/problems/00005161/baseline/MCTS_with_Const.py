import cadquery as cq
# Dimensions
base_diameter = 0.38527
base_height = 0.256849
second_diameter = 0.256849
second_height = 0.493151
# Create first cylinder
result = cq.Workplane('XY').circle(base_diameter/2).extrude(base_height)
# Create second cylinder, positioned so its base is centered on the base of the first cylinder
result = result.union(
    cq.Workplane('XY').circle(second_diameter/2).extrude(second_height)
)
result.val().exportStl("MCTS_with_Const.stl")