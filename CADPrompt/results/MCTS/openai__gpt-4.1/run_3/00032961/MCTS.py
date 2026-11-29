import cadquery as cq

# Dimensions
length = 1.49973       # Plate overall length
width = 0.16071        # Plate width
thickness = 0.05357    # Plate thickness
hole_dia = 0.080357    # Hole diameter
radius = width / 2     # Semi-circular end radius

# Create the base plate profile with semi-circular ends
sketch = (
    cq.Workplane("XY")
    .hLine(length - width)  # Draw long side (leaving space for semicircle)
    .radiusArc((length - width, radius), radius)  # First semi-circular end
    .hLine(-(length - width))
    .radiusArc((0, 0), radius)  # Second semi-circular end
    .close()
)

# Extrude the profile to thickness
plate = sketch.extrude(thickness)

# Positions for holes, centered on each semi-circular end
hole_offset = (length / 2) - radius
holes = [ (hole_offset, 0), (-hole_offset, 0) ]

# Cut the two holes
for (x, y) in holes:
    plate = plate.faces('>Z').workplane(centerOption="CenterOfMass").center(x, y).hole(hole_dia)

# Export the result
plate.val().exportStl("MCTS.stl")