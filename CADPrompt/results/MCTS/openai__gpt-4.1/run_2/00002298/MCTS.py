import cadquery as cq

# Dimensions for the main prism
length = 0.75
width = 0.28043
height = 0.02045

# Dimensions for the cut-out
cut_length = 0.318403
cut_width = 0.157741
# Offset of the cut-out along width (Y axis)
cut_offset_y = 0.021963

# Build the main rectangular prism
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate the center position for the cut-out
# The cut-out is centered along the length (X), so x = 0
# For Y: center is at 0, then offset above midpoint by cut_offset_y
cut_y_center = cut_offset_y
# The cut should go through the entire height, so cut_depth = height + a bit extra
cut_depth = height + 0.01  # Extra to guarantee through cut

# Make the cut-out
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, cut_y_center)
    .rect(cut_length, cut_width)
    .cutBlind(-cut_depth)
)

# Rotate the entire part by -90 degrees around the X axis
result = result.rotate((0, 0, 0), (1, 0, 0), -90)

# Optionally, re-center the part so its base lies on the XY plane and it is centered properly
# After rotation, the original Z (height) becomes Y, so shift by height / 2 along Y to set base at Y=0
# The original Y (width) becomes Z, so shift by width / 2 along Z to center it
result = result.translate((0, height / 2, -width / 2))

# Export as STL
result.val().exportStl("MCTS.stl")