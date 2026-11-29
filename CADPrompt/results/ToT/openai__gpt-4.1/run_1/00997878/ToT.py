import cadquery as cq

# Main block dimensions
block_length = 0.448905  # X direction
block_width = 0.75      # Y direction
block_height = 0.136861 # Z direction

# Hole dimensions
hole_length = 0.328467  # X direction
hole_width = 0.229927   # Y direction
hole_corner_radius = 0.025  # Reasonable fillet for rounded corners

# Hole spacing
hole_spacing = 0.104015  # Space between holes (edge to edge)

# Calculate hole positions (symmetrical about Y axis)
hole_centers_y = [
    -(hole_width/2 + hole_spacing/2),
    (hole_width/2 + hole_spacing/2)
]

# Start with the main rectangle
result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Cut the two holes with rounded corners
for y in hole_centers_y:
    # Create the hole shape as a rectangle with filleted corners
    hole = (
        cq.Workplane("XY")
        .center(0, y)
        .rect(hole_length, hole_width)
        .extrude(block_height + 0.01) # Slightly longer to ensure cut-through
        .edges("|Z")
        .fillet(hole_corner_radius)
    )
    result = result.cut(hole)

# Export to STL
result.val().exportStl("ToT.stl")