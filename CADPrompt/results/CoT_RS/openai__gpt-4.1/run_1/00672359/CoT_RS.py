import cadquery as cq

# Side length of the square
side = 0.32592
# Extrusion height
height = 0.023387

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw the square
    .rect(side, side)
    # Draw the triangle attached to the top edge of the square
    .moveTo(-side/2, side/2)  # Move to left-top of the square
    .lineTo(side/2, side/2)   # Line to right-top of the square
    .lineTo(side/2, side/2 + side)  # Line up by 'side' units (vertical right angle)
    .close()  # Close back to starting point
    # Extrude the combined profile
    .extrude(height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
