import cadquery as cq
base_length = 0.75
base_width = 0.658737
base_height = 0.284211
step_length = 0.347368
step_height = 0.135789
points = [
    (0, 0),
    (base_length, 0),
    (base_length, base_height),
    (base_length - step_length, base_height),
    (base_length - step_length, base_height + step_height),
    (0, base_height + step_height),
    (0, 0)
]
profile = cq.Workplane("XY").polyline(points).close()
result = profile.extrude(base_width)
result.val().exportStl("MCTS_with_Const.stl")
