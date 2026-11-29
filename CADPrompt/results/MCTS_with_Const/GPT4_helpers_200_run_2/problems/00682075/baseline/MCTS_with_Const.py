import cadquery as cq
# Define dimensions for steps
base_length = 0.75
step_height = 0.5
extrude_depth = 0.25
step_reduction = 0.25
# Points for the stepped profile (side view, on XY)
pts = [
    (0, 0),
    (base_length, 0),
    (base_length, step_height),
    (base_length - step_reduction, step_height),
    (base_length - step_reduction, step_height * 2),
    (base_length - step_reduction * 2, step_height * 2),
    (base_length - step_reduction * 2, step_height * 3),
    (0, step_height * 3),
    (0, 0)
]
# Create the stepped profile
profile = cq.Workplane("XY").polyline(pts).close()
# Extrude the profile
result = profile.extrude(extrude_depth)
# Translate the solid
result = result.translate((0.375, -0.25, -0.020659))
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")