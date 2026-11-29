import cadquery as cq

# Main plate dimensions
plate_length = 0.03547       # X direction (short side)
plate_width = 1.27689        # Y direction (long side)
plate_height = 0.14188       # Z direction (thickness)

# Hole (rectangular cutout) dimensions
hole_length = 0.03547        # X direction (same as plate length)
hole_width = 0.5677508       # Y direction
hole_height = 0.094585       # Z direction (extrude cut depth)
hole_spacing = 0.047292      # Y direction, gap between the two holes

# Compute positions for hole centers (Y direction)
usable_width = plate_width - hole_width * 2 - hole_spacing
# The holes should be symmetric about the Y axis and not touch the edges.
# Calculate the Y coordinates for the hole centers
hole1_center_y = - (hole_spacing / 2 + hole_width / 2)
hole2_center_y = + (hole_spacing / 2 + hole_width / 2)

# Both holes are centered in X, so x = 0
hole_center_x = 0.0

# Create the main plate, centered at (0,0,0)
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Cut the two holes from the top face
# Move to the top face
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints([
        (hole_center_x, hole1_center_y),
        (hole_center_x, hole2_center_y)
    ])
    .rect(hole_length, hole_width)
    .cutBlind(-hole_height)
)

# Translate the final part: offset in y by 0.111555, and z so it's centered (so bottom at -plate_height/2, top at +plate_height/2)
final_part = result.translate((0, 0.111555, -plate_height/2))

# Export as STL
final_part.val().exportStl("MCTS.stl")