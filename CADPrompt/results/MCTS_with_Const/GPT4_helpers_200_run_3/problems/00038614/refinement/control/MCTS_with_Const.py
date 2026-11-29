import cadquery as cq
# The verification feedback says the extrusion height is too small in the output (measured ~0.00177, expected 0.00265).
# This suggests the model's vertical axis is not aligned with the extrusion direction.
# To ensure correct extrusion height, explicitly extrude along Z (height) after sketching on XY.
# The padding is interpreted as the distance from each edge of the outer frame to the inner cutout.
outer_length = 1.5
outer_width = 1.5
padding = 0.17649
height = 0.00265
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding
result = (
    cq.Workplane('XY')
    .rect(outer_length, outer_width)
    .rect(inner_length, inner_width)
    .extrude(height)
)
result.val().exportStl("MCTS_with_Const.stl")
