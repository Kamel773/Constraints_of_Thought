import cadquery as cq
# Dimensions
base_dia = 0.38527
base_height = 0.256849
upper_dia = 0.256849
upper_height = 0.493151
# First cylinder (base)
result = cq.Workplane('XY').circle(base_dia/2).extrude(base_height)
# Second cylinder (attached to center of base's bottom)
result = result.union(
    cq.Workplane('XY').workplane(offset=-upper_height).circle(upper_dia/2).extrude(upper_height)
)
result.val().exportStl("MCTS_with_Const.stl")
