import cadquery as cq

# Parameters
dim = 0.86802  # Square side and semicircle diameter
extrude_height = 0.152284

# Start with the square on the XY plane, centered at origin
result = (
    cq.Workplane("XY")
    .rect(dim, dim, centered=True)
    # Move to the top edge center of the square
    .moveTo(0, dim/2)
    # Draw the semicircle: arc from left to right, counterclockwise, with center above the top edge
    .radiusArc((dim/2, dim/2), -dim/2)  # From (0, dim/2) to (dim/2, dim/2), center at (0, dim/2 + dim/2)
    .radiusArc((-dim/2, dim/2), -dim/2) # Back to left
    .close()
    .extrude(extrude_height)
)

result.val().exportStl("MCTS.stl")