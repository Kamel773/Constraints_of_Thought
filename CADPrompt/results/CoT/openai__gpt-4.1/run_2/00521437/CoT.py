import cadquery as cq

# Dimensions (all in units as provided)
plate_length = 0.03547
plate_width = 1.27689
plate_height = 0.14188

hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585

padding_between_holes = 0.047292

total_holes_width = 2 * hole_width + padding_between_holes

# Compute the Y centers of each hole so they're symmetric, spaced, and not touching the edge
# The holes are located along the width (Y axis)
# Distance from edge = (plate_width - total_holes_width) / 2
edge_padding_y = (plate_width - total_holes_width) / 2

hole1_center_y = -plate_width/2 + edge_padding_y + hole_width/2
hole2_center_y = hole1_center_y + hole_width + padding_between_holes

# Both holes are centered along the X axis
hole_center_x = 0.0

# Extrude the main plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Cut first hole
plate = (
    plate.faces('>Z')
    .workplane(centerOption="CenterOfMass")  # Corrected: 'centerOfMass' to 'CenterOfMass' (case-sensitive in CadQuery)
    .center(hole_center_x, hole1_center_y)
    .rect(hole_length, hole_width)
    .cutBlind(-hole_height)
)

# Cut second hole
plate = (
    plate.faces('>Z')
    .workplane(centerOption="CenterOfMass")  # Corrected: 'centerOfMass' to 'CenterOfMass'
    .center(hole_center_x, hole2_center_y)
    .rect(hole_length, hole_width)
    .cutBlind(-hole_height)
)

# Translate: Center in X and Z, offset in Y
y_offset = 0.111555
z_offset = -plate_height/2
final_part = plate.translate((0, y_offset, z_offset))

# Export to STL
final_part.val().exportStl("CoT.stl")
