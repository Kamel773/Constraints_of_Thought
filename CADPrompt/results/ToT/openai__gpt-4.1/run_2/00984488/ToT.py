import cadquery as cq

# Parameters
d = 0.86802  # Square side and semicircle diameter
h = 0.152284 # Extrude height
r = d / 2

# Create a new workplane
result = (
    cq.Workplane("XY")
    # Draw the square
    .rect(d, d)
    # Move to the center of the top edge
    .moveTo(0, d/2)
    # Draw the semicircle (arc from left to right over the top)
    .radiusArc((0, d), -r)
    .close()
    # Extrude to height
    .extrude(h)
)

# Export as STL
result.val().exportStl("ToT.stl")