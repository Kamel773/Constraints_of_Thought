import cadquery as cq
base_length = 0.75
step_width = 0.5
step_depth = 0.25
step_height = 0.25
extrude_depth = 0.25
# Heights for each step
h0 = 0
h1 = step_height
h2 = step_height * 2
h3 = step_height * 3
# Lengths at each step
l0 = base_length
l1 = base_length - step_depth
l2 = base_length - step_depth * 2
# Define profile points (side view, x = length, y = height)
pts = [
    (0, h0),                 # Bottom left of base
    (l0, h0),                # Bottom right of base
    (l0, h1),                # Top right of base (start of 2nd step)
    (l1, h1),                # Top left of 2nd step
    (l1, h2),                # Top right of 2nd step
    (l2, h2),                # Top left of 3rd step
    (l2, h3),                # Top right of 3rd step
    (0, h3),                 # Top left of 3rd step
    (0, h0)                  # Close the profile
]
# Create the closed profile and extrude along Y to make the width
profile = cq.Workplane("XY").polyline(pts).close()
result = profile.extrude(step_width)
# Move to requested position
result = result.translate((0.375, -0.25, -0.020659))
result.val().exportStl("MCTS_with_Const.stl")
