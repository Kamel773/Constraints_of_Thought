import cadquery as cq

# Dimensions
block_length = 0.448905  # X direction
block_width = 0.75       # Y direction
block_height = 0.136861  # Z direction

hole_length = 0.328467   # X direction
hole_width = 0.229927    # Y direction
hole_corner_radius = 0.025  # Reasonable fillet for cinder block holes

# Holes: space between them (Y direction)
hole_spacing = 0.104015

# Calculate Y positions for the holes (centered, symmetrical)
holes_center_y_offset = (hole_width + hole_spacing) / 2

# Start the main block
result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Make the holes (rounded rectangle = slot)
hole_profile = (
    cq.Workplane("XY")
    .center(0, +holes_center_y_offset)
    .rect(hole_length, hole_width, forConstruction=False)
    .fillet(hole_corner_radius, (cq.selectors.TypeSelector('Edge')))
)
hole_profile2 = (
    cq.Workplane("XY")
    .center(0, -holes_center_y_offset)
    .rect(hole_length, hole_width, forConstruction=False)
    .fillet(hole_corner_radius, (cq.selectors.TypeSelector('Edge')))
)

# Cut both holes
result = result.cut(hole_profile.extrude(block_height + 0.01))
result = result.cut(hole_profile2.extrude(block_height + 0.01))

# Export to STL
result.val().exportStl("ToT.stl")