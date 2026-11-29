from cadquery import cq

# Define the dimensions
length = 0.875
width = 0.15
fillet_radius = 0.025
height = 1.5
hole_diameter = 0.3
num_holes = 2
hole_length_padding = 0.1
hole_height_padding = -0.5

# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(length, width)

# Extrude the sketch to a height
extruded_rect = rect.extrude(height)

# Round two corners of the same long edge of the rectangle
extruded_rect = extruded_rect.fillet(fillet_radius)

# Create two small, evenly-spaced circular holes on the same side as the rounded corners
hole_spacing = (length - 2 * hole_diameter) / (num_holes - 1)
holes = []
for i in range(num_holes):
    hole_x = hole_length_padding + (i * (hole_spacing + hole_diameter))
    hole_y = hole_height_padding
    hole = cq.Workplane("XY").circle(hole_diameter / 2).extrude(height)
    hole = hole.translate((hole_x, hole_y, 0))
    holes.append(hole)

# Subtract the holes from the extruded rectangle
result = extruded_rect
for hole in holes:
    result = result.cut(hole)

# Export the result as an STL file
result.val().exportStl("Const.stl")