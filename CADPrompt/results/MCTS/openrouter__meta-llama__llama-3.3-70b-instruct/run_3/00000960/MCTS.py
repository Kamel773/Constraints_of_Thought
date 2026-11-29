from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.75 units in length and 0.75 units in width as the base shape.
main_rect = cq.Workplane("XY").rect(0.75, 0.75)

# Step 2: Extrude the base sketch to a height of 0.00195 units to create the main rectangular solid.
main_rect = main_rect.extrude(0.00195)

# Step 3: Sketch a smaller rectangle with dimensions 0.281257 units in length and 0.0625 units in width, positioned to the right of the main rectangle, aligned with its midpoint in the height direction.
smaller_rect = cq.Workplane("XY").rect(0.281257, 0.0625).translate((0.75, 0, 0.00195/2))

# Step 4: Extrude the smaller sketch to the same height as the main rectangle, creating the secondary rectangular solid connected to the right edge of the main rectangle.
smaller_rect = smaller_rect.extrude(0.00195)

# Combine the two rectangles
result = main_rect.union(smaller_rect)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")