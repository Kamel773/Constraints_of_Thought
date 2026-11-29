import cadquery as cq
outer_length = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_length = 1.44759
inner_fillet = 0.13103
# Create the outer square with rounded corners
outer = (
    cq.Workplane("XY")
    .rect(outer_length, outer_length)
    .extrude(height)
    .edges('|Z').fillet(outer_fillet)
)
# On the top face, create the inner square with rounded corners
inner = (
    cq.Workplane("XY")
    .rect(inner_length, inner_length)
    .extrude(height + 0.02)
    .edges('|Z').fillet(inner_fillet)
)
# Cut the inner from the outer to make the mold
result = outer.cut(inner.translate((0, 0, height - 0.01)))
# Center the object vertically
result = result.translate((0, 0, height / 2))
result.val().exportStl("MCTS_with_Const.stl")