# CadQuery script to model a thin plate with two symmetric rectangular holes
import cadquery as cq

# Plate dimensions
plate_length = 0.03547    # X direction
plate_width = 1.27689     # Y direction
plate_height = 0.14188    # Z direction

# Hole dimensions
hole_length = 0.03547     # X direction (same as plate)
hole_width = 0.5677508    # Y direction
hole_height = 0.094585    # Z direction (depth of cut)
hole_spacing = 0.047292   # Gap between holes (Y direction)

# Calculate Y positions for the two holes (centered, symmetric)
holes_center_to_center = hole_width + hole_spacing
hole1_y = -holes_center_to_center/2
hole2_y = holes_center_to_center/2

# Start modeling
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Add the two holes by cutting (negatively extruding) rectangles
for y in [hole1_y, hole2_y]:
    # Select only the TOP face (should be unique and co-planar)
    result = (
        result.faces("<Z")
        .workplane(centerOption='CenterOfMass')
        .center(0, y)
        .rect(hole_length, hole_width)
        .cutBlind(-hole_height)
    )

# Translate to center in Z and offset in Y
offset_y = 0.111555
result = result.translate((0, offset_y, -plate_height/2))

# Export to STL
result.val().exportStl("MCTS.stl")