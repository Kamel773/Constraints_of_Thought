import cadquery as cq

# Parameters
side = 0.86802
height = 0.152284
radius = side / 2

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw the square
    .rect(side, side)
    # Move to the center of the top edge of the square
    .moveTo(0, side/2)
    # Draw the semicircle (diameter = side)
    .threePointArc((radius, side/2), (0, side/2 + radius))
    .threePointArc((-radius, side/2), (0, side/2))
    # Close the wire
    .close()
    # Extrude to height
    .extrude(height)
)

# Export to STL
result.val().exportStl("ToT.stl")