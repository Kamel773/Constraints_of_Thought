import cadquery as cq

# Dimensions for the plate
plate_length = 0.03547  # x-axis
plate_width = 1.27689   # y-axis
plate_height = 0.14188  # z-axis

# Hole (rectangular cutout) dimensions
hole_length = 0.03547    # x-axis (same as plate)
hole_width = 0.5677508   # y-axis
hole_height = 0.094585   # z-axis (extrude depth)

# Padding between holes and from the edges
padding_between_holes = 0.047292  # y-axis spacing between holes

# Calculate total area occupied by holes and their spacing in y direction
holes_total_y = 2 * hole_width + padding_between_holes

# Calculate y positions for the holes (centered on the plate, with padding)
y_center = 0  # reference for centering
hole1_y = - (padding_between_holes / 2 + hole_width / 2)
hole2_y =   (padding_between_holes / 2 + hole_width / 2)

# Both holes are symmetrically placed on y, centered in x
hole_x = 0  # centered in x

# Create the main plate, centered at (0,0,0)
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Cut the first hole
plate = (
    plate.faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .center(hole_x, hole1_y)
    .rect(hole_length, hole_width)
    .cutBlind(-hole_height)
)
# Cut the second hole
plate = (
    plate.faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .center(hole_x, hole2_y)
    .rect(hole_length, hole_width)
    .cutBlind(-hole_height)
)

# Final translation: offset by 0.111555 in y, and center in z
# The plate by default is at z=0 (bottom face at z=0), so to center, move by -plate_height/2
final_part = plate.translate((0, 0.111555, -plate_height/2))

# Export as STL
final_part.val().exportStl("CoT_RS.stl")
