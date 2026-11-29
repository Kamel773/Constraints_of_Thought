import cadquery as cq

# Parameters from constraints
block_length = 0.448905
block_width = 0.229453  # As per CoT, ~0.5*length
block_height = 0.136861

hole_length = 0.328467
hole_width = 0.229927
hole_spacing = 0.104015  # Space between holes (edge-to-edge)
hole_corner_radius = 0.02  # Reasonable positive value for rounded corners

# Calculate total horizontal span occupied by the holes and spacing
holes_total_span = 2 * hole_length + hole_spacing

# Block center
block_center_x = 0.0
block_center_y = 0.0

# The center-to-center distance between the two holes
hole_center_distance = hole_length + hole_spacing

# The left and right hole center x positions, symmetric about the block center
hole1_center_x = -hole_center_distance / 2
hole2_center_x =  hole_center_distance / 2
hole_center_y = 0.0  # Centered vertically

# Start building the block
result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Cut the two holes through all
for x in [hole1_center_x, hole2_center_x]:
    # Make 2D rectangle with rounded corners as a wire, then extrude
    profile = (
        cq.Workplane("XY")
        .center(x, hole_center_y)
        .rect(hole_length, hole_width)
        .val()
        .toPending()
        .edges()
        .fillet(hole_corner_radius)
        .workplane(offset=0)
        .extrude(block_height + 0.01)
    )
    result = result.cut(profile)

# Export the model
result.val().exportStl("Const.stl")