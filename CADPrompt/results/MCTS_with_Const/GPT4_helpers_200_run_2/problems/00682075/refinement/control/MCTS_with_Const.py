import cadquery as cq
base_length = 0.75
step_width = 0.5
extrude_depth = 0.25
step_reduction = 0.25
step_height = extrude_depth
# The profile is drawn in the YZ plane for correct orientation when extruding along X
# Bottom left corner is at (0, 0)
# Rectangle 1 (bottom): from (0,0) to (step_width, step_height)
# Rectangle 2 (middle): from (0, step_height) to (step_width, step_height*2), but length reduced
# Rectangle 3 (top): from (0, step_height*2) to (step_width, step_height*3), length reduced further
# We build the profile by plotting the outer contour counterclockwise
pts = [
    (0, 0),
    (base_length, 0),
    (base_length, step_height),
    (base_length - step_reduction, step_height),
    (base_length - step_reduction, step_height*2),
    (base_length - step_reduction*2, step_height*2),
    (base_length - step_reduction*2, step_height*3),
    (0, step_height*3),
    (0, 0)
]
profile = cq.Workplane("YZ").polyline(pts).close()
# Extrude along the X axis (width direction)
result = profile.extrude(step_width)
# Position so that the front left bottom corner is at (0.375, -0.25, -0.020659)
result = result.translate((0.375, -0.25, -0.020659))
result.val().exportStl("MCTS_with_Const.stl")
