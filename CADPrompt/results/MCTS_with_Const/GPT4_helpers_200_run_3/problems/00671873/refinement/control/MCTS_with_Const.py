import cadquery as cq
# Dimensions
base_length = 0.75
base_width = 0.658737
base_height = 0.284211
step_length = 0.347368
step_height = 0.135789
# Create the base block
base = cq.Workplane("XY").box(base_length, base_width, base_height, combine=False)
# Create the second step block and position it
step = (
    cq.Workplane("XY")
    .box(step_length, base_width, step_height, combine=False)
    .translate(((base_length - step_length)/2, 0, (base_height + step_height)/2))
)
# Union the two blocks
result = base.union(step)
result.val().exportStl("MCTS_with_Const.stl")
