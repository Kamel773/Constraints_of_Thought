from cadquery import cq

# Create a rectangular base plate
base_plate = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.75)

# Sketch a smaller rectangle for the cutout
smaller_rect = cq.Workplane("XY").rect(0.25, 0.5).extrude(0.5)

# Position the smaller rectangle in the middle of the first rectangle, aligned with the top edge
smaller_rect = smaller_rect.translate((0.75/2 - 0.25/2, 0, 0.75))

# Negatively extrude the smaller rectangle to create a cutout
result = base_plate.cut(smaller_rect.translate((0, 0, -0.25)))

# Save the result as an STL file
result.val().exportStl("Const.stl")