import cadquery as cq

# Dimensions
base_length = 0.75
step_height = 0.25
step_depth = 0.5
step_reduction = 0.25

# Calculate the lengths of each step
lengths = [base_length - i * step_reduction for i in range(3)]

# Starting from the bottom left corner at (0,0)
pts = []
# Bottom step
pts.append((0, 0))  # bottom left
pts.append((lengths[0], 0))  # bottom right
pts.append((lengths[0], step_height))  # top right of first step
# Second step
pts.append((lengths[1], step_height))  # step inwards
pts.append((lengths[1], step_height * 2))  # up
# Third step
pts.append((lengths[2], step_height * 2))  # step inwards
pts.append((lengths[2], step_height * 3))  # up to top
pts.append((0, step_height * 3))  # top left
# Close the shape

side_profile = cq.Workplane("XY").polyline(pts).close()

# Extrude along Y (depth) by 0.5 units
pedestal = side_profile.extrude(step_depth)

# Translate to the required position
final_obj = pedestal.translate((0.375, -0.25, -0.020659))

final_obj.val().exportStl("MCTS_with_CoT.stl")