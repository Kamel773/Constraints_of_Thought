import cadquery as cq

# Parameters
total_length = 0.75  # length of the 'L' (X direction)
total_width = 0.75   # width of the 'L' (Y direction)
height = 0.1875      # height/thickness of the 'L' (Z direction)
leg_width = 0.25     # width of each leg of the 'L'

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw the outer rectangle
    .rect(total_length, total_width)
    # Draw the inner rectangle to cut out (to make the 'L' shape)
    .rect(total_length - leg_width, total_width - leg_width)
    .extrude(height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
