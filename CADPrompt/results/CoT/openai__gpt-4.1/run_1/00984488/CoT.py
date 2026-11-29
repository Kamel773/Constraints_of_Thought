import cadquery as cq

# Dimensions
square_size = 0.86802
semicircle_diameter = 0.86802
extrude_height = 0.152284
radius = semicircle_diameter / 2

# Create the square sketch
sketch = (
    cq.Workplane('XY')
    .rect(square_size, square_size)
)

# Attach a semicircle at the top edge of the square
# The center of the semicircle is at (0, square_size/2)
sketch = (
    sketch
    .moveTo(0, square_size/2)
    .radiusArc((radius, square_size/2), -radius)
    .threePointArc((0, square_size/2 + radius), (-radius, square_size/2))
    .close()
)

# Extrude the combined profile
result = sketch.extrude(extrude_height)

# Export to STL
result.val().exportStl("CoT.stl")
