import cadquery as cq

# Main block dimensions
length = 0.448905   # X direction
width = 0.75       # Y direction
height = 0.136861  # Z extrusion

# Hole dimensions
hole_length = 0.328467   # X direction
hole_width = 0.229927    # Y direction
hole_corner_radius = 0.025  # Reasonable fillet for rounded corners

# Hole spacing
distance_between_holes = 0.104015

# Calculate Y positions for holes (symmetrical about center)
hole_center_y = (hole_width/2 + distance_between_holes/2)
hole_centers = [hole_center_y, -hole_center_y]

# Start with base block
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Create holes with rounded corners
for y in hole_centers:
    hole_profile = (
        cq.Workplane("XY")
        .center(0, y)
        .rect(hole_length, hole_width)
        .extrude(height + 0.01)
    )
    # Fillet the side (vertical) edges
    extruded_hole = (
        hole_profile
        .edges("|Z")
        .fillet(hole_corner_radius)
    )
    # Cut the extruded, filleted hole
    result = result.cut(extruded_hole)

# Export to STL
result.val().exportStl("CoT.stl")
