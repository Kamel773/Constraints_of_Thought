import cadquery as cq

# Parameters
horizontal_length = 0.024896
vertical_length = 0.752339
extrude_depth = 0.018672
horizontal_height = 0.04  # approximate thickness of the "L" arm
vertical_width = 0.04    # approximate thickness of the "L" stem
curve_offset = 0.08      # how far the curve bows out from the vertical

# Start sketch
sketch = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(horizontal_length, 0)
    # Spline curve for the vertical section
    .spline([
        (horizontal_length + 0.01, curve_offset),
        (horizontal_length + 0.01, vertical_length * 0.5),
        (horizontal_length, vertical_length),
    ])
    .lineTo(horizontal_length - vertical_width, vertical_length)
    # Back down the inside of the vertical arm
    .lineTo(horizontal_length - vertical_width, horizontal_height)
    # Across the base of the "L"
    .lineTo(0, horizontal_height)
    .close()
)

# Extrude the profile
l_shape = sketch.extrude(extrude_depth)

# Export as STL
l_shape.val().exportStl("CoT.stl")