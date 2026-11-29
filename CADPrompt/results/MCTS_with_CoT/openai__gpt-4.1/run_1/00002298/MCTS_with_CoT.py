import cadquery as cq

# Dimensions for main prism
main_length = 0.75
main_width = 0.28043
main_height = 0.02045

# Dimensions for cut-out
cutout_length = 0.318403
cutout_width = 0.157741
cutout_offset = 0.021963  # Offset above width midpoint

# Create main prism centered at origin
result = cq.Workplane("XY").box(main_length, main_width, main_height)

# Calculate center position for the cut-out relative to the main prism
# Centered along length (X), offset in width (Y), on top face (Z)
cutout_center_x = 0  # Centered
cutout_center_y = cutout_offset  # Offset above center of width
cutout_center_z = main_height / 2  # On top face

# Make cut-out: position on top face, at calculated (x, y)
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_length, cutout_width)
    .cutBlind(-main_height)
)

# Rotate by -90 degrees around X-axis
def rotate_about_x(obj, angle_deg):
    return obj.rotate((0, 0, 0), (1, 0, 0), angle_deg)

result = rotate_about_x(result, -90)

# After rotation, ensure the part is centered at origin (optional, for alignment)
# Get bounding box center
bbox = result.val().BoundingBox()
center_x = (bbox.xmax + bbox.xmin) / 2
center_y = (bbox.ymax + bbox.ymin) / 2
center_z = (bbox.zmax + bbox.zmin) / 2
result = result.translate((-center_x, -center_y, -center_z))

result.val().exportStl("MCTS_with_CoT.stl")