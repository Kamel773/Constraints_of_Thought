import cadquery as cq

# Dimensions
length = 0.848067
rect_width = 0.197368
circle1_diam = 0.157782  # smaller end
circle2_diam = 0.196626  # larger end
hole_diam = 0.094737  # both holes
thickness = 0.03  # arbitrary extrusion thickness for the wrench

# Calculate positions
center_to_center = length - (circle1_diam/2) - (circle2_diam/2)

# Start a 2D sketch
sketch = (
    cq.Workplane("XY")
    # Place smaller circle at origin (left end)
    .moveTo(0, 0).circle(circle1_diam / 2)
    # Draw the rectangle connecting to the bigger circle
    .moveTo(circle1_diam / 2, -rect_width / 2)
    .lineTo(circle1_diam / 2 + center_to_center, -rect_width / 2)
    .lineTo(circle1_diam / 2 + center_to_center, rect_width / 2)
    .lineTo(circle1_diam / 2, rect_width / 2)
    .close()
    # Place larger circle at the far end
    .moveTo(circle1_diam / 2 + center_to_center, 0).circle(circle2_diam / 2)
)

# Extrude the profile
wrench = sketch.extrude(thickness)

# Cut holes in each circular end
wrench = (
    wrench
    # Hole at small end
    .faces('>Z').workplane(centerOption='CenterOfMass')
    .pushPoints([
        (0, 0),  # Small end circle is at origin
        (circle1_diam / 2 + center_to_center, 0)  # Large end circle
    ])
    .hole(hole_diam)
)

# Export as STL
wrench.val().exportStl("CoT_RS.stl")
