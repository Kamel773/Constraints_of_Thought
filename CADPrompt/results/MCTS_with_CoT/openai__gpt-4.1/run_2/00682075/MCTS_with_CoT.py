import cadquery as cq

# Define step dimensions
base_length = 0.75
step_height = 0.25
step_depth = 0.5

# Create the points for the side profile (starting from bottom-left, moving clockwise)
pts = [
    (0, 0),
    (base_length, 0),
    (base_length, step_height),
    (base_length - 0.25, step_height),
    (base_length - 0.25, step_height*2),
    (base_length - 0.5, step_height*2),
    (base_length - 0.5, step_height*3),
    (0, step_height*3),
    (0, 0)
]

# Create the 2D profile
profile = cq.Workplane('XY').polyline(pts).close().extrude(step_depth)

# Extrude the profile in the Z direction by 0.25 units (step_height)
solid = profile

# Translate to the final position
final = solid.translate((0.375, -0.25, -0.020659))

final.val().exportStl("MCTS_with_CoT.stl")