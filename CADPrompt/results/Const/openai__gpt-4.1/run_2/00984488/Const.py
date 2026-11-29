import cadquery as cq

# Parameters
square_size = 0.86802
semi_diameter = square_size
extrude_height = 0.152284

# Starting a 2D sketch on the XY plane
sketch = (
    cq.Workplane("XY")
    # Draw the square base, bottom-left at (0, 0)
    .rect(square_size, square_size)
    # Move to the center of the top edge of the square
    .moveTo(0, square_size/2)
    # Draw the semicircle so its flat side aligns with the top edge
    .threePointArc((semi_diameter/2, square_size/2), (0, square_size/2 + semi_diameter/2))
    .threePointArc((-semi_diameter/2, square_size/2), (0, square_size/2))
    # Close the profile
    .close()
)

# Extrude the sketch
result = sketch.extrude(extrude_height)

# Export to STL
result.val().exportStl("Const.stl")