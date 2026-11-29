import cadquery as cq

# Parameters
total_length = 0.75
total_width = 0.28043
total_height = 0.02045
pocket_length = 0.318403
pocket_width = 0.157741
offset_above_mid = 0.021963

# 1. Create the main rectangular prism
result = (
    cq.Workplane("XY")
    .rect(total_length, total_width)
    .extrude(total_height)
)

# 2. Calculate pocket center position
# Centered along X (length), Y is offset above midpoint
pocket_center_x = 0  # Centered
pocket_center_y = offset_above_mid  # Offset above Y midpoint
pocket_cut_depth = total_height  # Cut all the way through, or to the same as height

# 3. Cut the smaller rectangular pocket into the top face
result = (
    result.faces("+Z")
    .workplane(centerOption='CenterOfBoundBox')
    .center(pocket_center_x, pocket_center_y)
    .rect(pocket_length, pocket_width)
    .cutBlind(-pocket_cut_depth)
)

# 4. Rotate the part by -90 degrees around the X-axis and center it in 3D space
# Rotating -90 deg about X swaps Z and Y axes
result = result.rotate((0, 0, 0), (1, 0, 0), -90)

# Save to STL
result.val().exportStl("MCTS.stl")