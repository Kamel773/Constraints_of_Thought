from cadquery import cq

# Step 1: Create a rectangular base plate with specific dimensions.
result = cq.Workplane("XY").rect(0.231564, 0.028954).extrude(0.926255)

# Step 2: Sketch a smaller rectangle inside the original rectangle.
small_rect = cq.Workplane("XY").rect(0.12897, 0.007737).translate((0.050797, -0.014477))

# Step 3: Position the smaller rectangle at the bottom of the original object with a small gap.
small_rect = small_rect.translate((0, 0, 0.005463))

# Step 4: Negatively extrude the smaller rectangle to create a rectangular hole.
result = result.cut(small_rect.extrude(-0.479215))

# Step 5: Adjust the position of the entire part by translating it.
result = result.translate((-0.050509, -0.014477, 0.286873))

# Export the result as an STL file.
result.val().exportStl("Const.stl")