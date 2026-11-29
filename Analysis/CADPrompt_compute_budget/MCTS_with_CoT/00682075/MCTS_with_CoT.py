import cadquery as cq
# Step 1: Create 2D side profile with three connected rectangles (steps)
base_length = 0.75
step_depth = 0.25
step_height = 0.5
extrude_depth = 0.25

# Coordinates for the side profile (starting from bottom left and going CCW)
points = [
    (0, 0),                                # Bottom left
    (base_length, 0),                      # Bottom right (base)
    (base_length, step_height),            # Top right (base)
    (base_length - step_depth, step_height), # Right of second step
    (base_length - step_depth, 2*step_height), # Top right (second step)
    (base_length - 2*step_depth, 2*step_height), # Right of third step
    (base_length - 2*step_depth, 3*step_height), # Top right (third step)
    (0, 3*step_height),                    # Top left
    (0, 0)                                 # Closing the loop
]

profile = cq.Workplane("XY").polyline(points).close()
# Step 2: Extrude the closed profile
solid = profile.extrude(extrude_depth)
# Step 3: Translate the solid to the specified position
result = solid.translate((0.375, -0.25, -0.020659))
result.val().exportStl("MCTS_with_CoT.stl")