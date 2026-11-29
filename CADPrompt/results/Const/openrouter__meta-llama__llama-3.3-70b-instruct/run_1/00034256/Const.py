from cadquery import cq

# Create a U-shaped sketch with specified base and width dimensions.
base_length = 0.75
width = 0.3
U_shape = cq.Sketch()
U_shape_rect = U_shape.rect(base_length, width)

# Translate the rectangle
U_shape_translated = U_shape_rect.translate((0, 0))

# Fill in the empty space of the U-shape, aligning walls with base dimensions.
filled_U_shape = U_shape.rect(base_length, width).translate((0, -width))

# Close the open part of the U-shape with a wider rectangle.
rectangle_width = width + 0.45
U_shape_closed = U_shape.rect(rectangle_width, width).translate((-(rectangle_width-base_length)/2, -width))

# Extrude the sketch to form a 3D object with a base height of 0.15 units.
base_height = 0.15
extruded_U_shape = U_shape.rect(base_length, width).extrude(base_height)

# Add additional elements extending up to 0.45 units to resemble a U-shaped clamping bracket.
additional_height = 0.45 - base_height
extended_U_shape = extruded_U_shape.faces("<Z").fillet(0.05).extrude(additional_height)

# Save the output as STL file
result = extended_U_shape.val()
result.exportStl("Const.stl")