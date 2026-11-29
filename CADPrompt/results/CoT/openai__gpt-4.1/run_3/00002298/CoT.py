import cadquery as cq

# Dimensions of the main prism
length = 0.75      # X-axis
width = 0.28043    # Y-axis
height = 0.02045   # Z-axis

# Dimensions of the cut-out
cut_length = 0.318403   # X-axis
cut_width = 0.157741    # Y-axis
cut_depth = height      # Through all

# Offset for cut-out (from width center, positive Y direction)
cut_offset_y = 0.021963

# Create main rectangular prism
part = cq.Workplane("XY").box(length, width, height)

# Calculate cut-out center position relative to main prism center
cut_center_x = 0  # Centered along length
cut_center_y = cut_offset_y  # Offset above width midpoint
cut_center_z = 0  # Through the whole height

# Make the cut-out
part = (
    part
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .transformed(offset=(cut_center_x, cut_center_y, 0))
    .rect(cut_length, cut_width, forConstruction=False)
    .cutBlind(-height)
)

# Rotate the entire part by -90 degrees around the x-axis
part = part.rotate((0,0,0), (1,0,0), -90)

# The box is originally centered at (0,0,0), so after rotation,
# let's move it so its center is still at (0,0,0)
# After -90deg X rotation, the Y and Z axes swap (with Z inverted),
# so no translation is needed if centered originally.

# Export as STL
part.val().exportStl("CoT.stl")