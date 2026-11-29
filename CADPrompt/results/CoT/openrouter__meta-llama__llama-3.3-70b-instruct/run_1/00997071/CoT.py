from cadquery import cq

# Create a new CadQuery workplane
result = cq.Workplane('XY')

# Sketch the main rectangle
main_rect = result.rect(0.636792, 0.56638).val()

# Sketch the two smaller rectangles
smaller_rect = result.rect(0.113207, 0.141509)

# Position the smaller rectangles symmetrically on either side of the main rectangle
smaller_rect1 = smaller_rect.translate((0, 0.56638/2 + 0.141509/2)).val()
smaller_rect2 = smaller_rect.translate((0, -0.56638/2 - 0.141509/2)).val()

# Combine the main rectangle and the two smaller rectangles
combined_shape = main_rect.union(smaller_rect1).union(smaller_rect2)

# Extrude the combined shape to a height of 0.099057 units
extruded_shape = combined_shape.extrude(0.099057)

# Cut a circular hole with a diameter of 0.318396 units through the center of the extruded object
final_shape = extruded_shape.faces('<Z').hole(0.318396/2)

# Save the output as an STL file
final_shape.val().exportStl("CoT.stl")