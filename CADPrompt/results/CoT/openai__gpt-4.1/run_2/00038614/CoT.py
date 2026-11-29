import cadquery as cq

# Parameters
total_length = 1.5  # Outer length of the square frame
total_width = 1.5   # Outer width of the square frame
padding = 0.17649   # Inside padding (for the frame thickness)
height = 0.00265    # Extrusion height

# Calculate inner square dimensions
inner_length = total_length - 2 * padding
inner_width = total_width - 2 * padding

# Create the outer square and extrude first
result = cq.Workplane("XY").rect(total_length, total_width).extrude(height)
# Cut out the inner square to make a frame (extrude the inner cutout too)
result = result.cut(
    cq.Workplane("XY").rect(inner_length, inner_width).extrude(height)
)

# Export to STL
result.val().exportStl("CoT.stl")
