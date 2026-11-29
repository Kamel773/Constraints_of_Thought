import cadquery as cq

# Dimensions
outer_length = 0.448905  # along X
gap_between_holes = 0.104015
hole_length = 0.328467  # along X
hole_width = 0.229927  # along Y
block_width = 0.75      # along Y
block_height = 0.136861 # extrusion depth (Z)
corner_radius = 0.02    # for hole corners

# Calculate Y positions for holes (symmetrical about centerline)
holes_total_width = 2 * hole_width + gap_between_holes
hole_center_offset = (hole_width / 2) + (gap_between_holes / 2)
hole_centers = [ -hole_center_offset, hole_center_offset ]

# Start a workplane at the origin
result = (
    cq.Workplane("XY")
    # Draw the outer rectangle
    .rect(outer_length, block_width)
    # Extrude to block height
    .extrude(block_height)
)

# Cut the two rounded rectangular holes
for y_center in hole_centers:
    # Create a 2D slot shape and apply fillet to its corners before extrusion
    slot_2d = (
        cq.Workplane("XY")
        .center(0, y_center)
        .rect(hole_length, hole_width)
    )
    # Apply fillet to the PROFILE, *after* extrusion (must have a solid)
    slot = slot_2d.extrude(block_height)
    slot = slot.faces('>Z').wires().toPending().fillet(corner_radius)
    # Subtract the slot from the block
    result = result.cut(slot)

# Export to STL
result.val().exportStl("CoT_RS.stl")
