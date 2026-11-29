# Import the necessary library
from cadquery import cq

# Define the dimensions
length = 0.875
width = 0.15
fillet_radius = 0.025
height = 1.5
hole_diameter = 0.3
padding_length = -0.639071
padding_height = -0.639071

# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(length, width)

# Round two corners of the same long edge of the rectangle
rounded_rect = rect.fillet(fillet_radius)

# Extrude the sketch to a height
extruded_rect = rounded_rect.extrude(height)

# Create two small, evenly-spaced circular holes on the same side as the rounded corners
holes = (
    cq.Workplane("XY")
    .moveTo(length / 2 - hole_diameter / 2 + padding_length, width / 2 + padding_height)
    .circle(hole_diameter / 2)
    .extrude(height)
    .union(
        cq.Workplane("XY")
        .moveTo(length / 2 - hole_diameter / 2 - (length - hole_diameter) / 2 + padding_length, width / 2 + padding_height)
        .circle(hole_diameter / 2)
        .extrude(height)
    )
)

# Subtract the holes from the extruded rectangle
result = extruded_rect.cut(holes)

# Export the result as an STL file
result.val().exportStl("Const.stl")