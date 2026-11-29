from cadquery import Assembly, Workplane

# Create a new CadQuery assembly
assy = Assembly()

# Create a sketch of a long vertical rectangle
vertical_rect = Workplane('XY').rect(0.036, 0.0135).extrude(0.9)

# Create a sketch of a smaller horizontal rectangle
horizontal_rect = Workplane('XY').rect(0.24, 0.0135).extrude(0.036)

# Translate the horizontal rectangle to the desired position
horizontal_rect = horizontal_rect.translate((0,0, 0.9 - 0.15))

# Combine the vertical and horizontal rectangles
result = vertical_rect.union(horizontal_rect)

# Save the result as an STL file
result.val().exportStl("CoT.stl")