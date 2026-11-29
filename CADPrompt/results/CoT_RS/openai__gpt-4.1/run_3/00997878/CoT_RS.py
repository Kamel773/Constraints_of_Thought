import cadquery as cq

# Dimensions
total_length = 0.448905  # x direction
total_width = 0.75       # y direction
thickness = 0.136861     # extrusion depth

# Hole dimensions
hole_length = 0.328467   # x direction
hole_width = 0.229927    # y direction
hole_corner_radius = 0.02  # rounded corner radius (can be adjusted)
hole_spacing = 0.104015  # space between holes (y direction)

# Calculate center positions for holes
y_offset = (hole_width / 2.0) + (hole_spacing / 2.0)
hole_centers = [y_offset, -y_offset]

# Start block
def make_cinder_block():
    # Main rectangle
    block = (
        cq.Workplane("XY")
        .rect(total_length, total_width)
        .extrude(thickness)
    )

    # Create holes as extruded rectangles and cut with rounded corners
    for center_y in hole_centers:
        # The fillet operation only works on solids, so extrude first, then fillet edges.
        hole = (
            cq.Workplane("XY")
            .center(0, center_y)
            .rect(hole_length, hole_width)
            .extrude(thickness + 0.01)  # ensure through cut
        )
        # Fillet edges AFTER extrude, on the top face perimeter
        hole = hole.edges('|Z').fillet(hole_corner_radius)
        block = block.cut(hole)
    return block

# Generate the object
result = make_cinder_block()

# Export as STL
result.val().exportStl("CoT_RS.stl")
