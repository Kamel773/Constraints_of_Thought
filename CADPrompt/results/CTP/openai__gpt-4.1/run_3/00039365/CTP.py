import cadquery as cq

# Define the points of the profile
pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]

# Calculate center of rectangle (for later centering)
center_x = (0.6147 + 1.500795 + 0.886095 + 0) / 4
center_y = (0 + 0 + 0.354438 + 0.354438) / 4

# Rectangle size and extrusion height
sw, sh = 0.306589, 0.25874
h = 0.425326

# Build the model
result = (
    cq.Workplane('XY')
    .polyline(pts).close().extrude(h)
    .faces('>Z')  # Select only the top face (co-planar)
    .workplane(centerOption='CenterOfMass')
    # Proper centering for rectangle cut
    .center(
        center_x - ((max([p[0] for p in pts]) + min([p[0] for p in pts])) / 2),
        center_y - ((max([p[1] for p in pts]) + min([p[1] for p in pts])) / 2)
    )
    .rect(sw, sh, forConstruction=False)
    .cutBlind(-h)
)

# Export the result as STL
result.val().exportStl('CTP.stl')