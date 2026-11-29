import cadquery as cq
# Three-step pedestal dimensions
base_length = 0.75
step_width = 0.5
step_depth = 0.25
extrude_depth = 0.25
# Coordinates for the side profile (viewed from the side: X=length, Y=height)
# Start from bottom left, move up left side, across each step, down right side, and back.
pts = [
    (0, 0),  # bottom left
    (base_length, 0),  # bottom right
    (base_length, step_width),  # up to base step height
    (base_length - step_depth, step_width),  # left to 2nd step
    (base_length - step_depth, step_width*2),  # up to 2nd step height
    (base_length - step_depth*2, step_width*2),  # left to 3rd step
    (base_length - step_depth*2, step_width*3),  # up to 3rd step height
    (0, step_width*3),  # left to top left
    (0, 0)  # close profile
]
# Create the profile and extrude in the Z direction
profile = cq.Workplane("XZ").polyline(pts).close()
result = profile.extrude(extrude_depth)
# Translate as requested
result = result.translate((0.375, -0.25, -0.020659))
result.val().exportStl("MCTS_with_Const.stl")
