import cadquery as cq

# Parameters
dim = 0.86802    # Square side and semicircle diameter
height = 0.152284
radius = dim / 2

# Build the 2D profile
result = (
    cq.Workplane('XY')
    # Draw square
    .rect(dim, dim)
    # Move to the midpoint of the top edge
    .moveTo(0, dim / 2)
    # Draw the semicircle (clockwise from left to right)
    .radiusArc((radius, dim / 2), -radius)
    .radiusArc((0, dim / 2), -radius)
    .close()
    # Extrude
    .extrude(height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")