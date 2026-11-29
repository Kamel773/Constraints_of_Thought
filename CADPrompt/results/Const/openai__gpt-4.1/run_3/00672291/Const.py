import cadquery as cq

# Dimensions (in units as specified)
main_body_length = 0.75      # Length of the main vertical part
main_body_height = 0.3       # Height of the main vertical part
main_body_thickness = 0.015  # Thickness (also the extrusion depth)
extension_width = 0.15       # Width of the top extension (horizontal part)
extension_height = main_body_thickness  # Height of the extension (same as thickness)

# Create a new 2D workplane for the sketch
sketch = cq.Workplane("XY")

# Step 1: Draw main body rectangle (lower left at (0, 0))
sketch = sketch.rect(main_body_length, main_body_height, centered=False)

# Step 2: Draw the top extension rectangle on the SAME workplane
# Use each() to add the extension profile
sketch = sketch.rect(extension_width, extension_height, centered=False)
sketch = sketch.translate((main_body_length - extension_width, main_body_height - extension_height, 0))

# The above approach is not correct for making an L-shaped profile in CadQuery.
# Instead, let's use the 'polyline' method to define the L-shape as a single wire:
l_shape = [
    (0, 0),
    (main_body_length, 0),
    (main_body_length, main_body_height - extension_height),
    (main_body_length - extension_width, main_body_height - extension_height),
    (main_body_length - extension_width, main_body_height),
    (0, main_body_height),
    (0, 0)
]
sketch = cq.Workplane("XY").polyline(l_shape).close().toPending()

# Step 3: Extrude the L-shaped profile to create the 3D bracket
bracket = sketch.extrude(main_body_thickness)

# Export as STL
bracket.val().exportStl("Const.stl")