from cadquery import cq

# Create a new CadQuery assembly is not needed in this case

# Create a sketch of a long vertical rectangle
vertical_rect = cq.Workplane("XY").rect(0.036, 0.0135).extrude(0.9)

# Create a sketch of a smaller horizontal rectangle
horizontal_rect = cq.Workplane("XY").translate((0,0.75)).rect(0.24, 0.0135).extrude(0.036)

# Combine the two rectangles
result = vertical_rect.union(horizontal_rect)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")