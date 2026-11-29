import cadquery as cq
base_length = 0.75
base_height = 0.284211
width = 0.658737
step_length = 0.347368
step_height = 0.135789
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    .lineTo(base_length - step_length, base_height)
    .lineTo(base_length - step_length, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
)
result = profile.extrude(width)
result.val().exportStl("MCTS_with_Const.stl")