from cadquery import cq

# Step 1: Sketch a vertical rectangle with dimensions 0.036 meters in length and 0.0135 meters in width.
vertical_rect = cq.Workplane("XY").rect(0.036, 0.0135)

# Step 2: Extrude the vertical rectangle to a height of 0.9 meters to create the main body of the T-shaped object.
main_body = vertical_rect.extrude(0.9)

# Step 3: Sketch a horizontal rectangle with dimensions 0.24 meters in length and 0.0135 meters in width, positioned 0.15 meters below the top of the vertical rectangle.
horizontal_rect = cq.Workplane("XY").rect(0.24, 0.0135).translate((0, 0, 0.9 - 0.15))

# Step 4: Extrude the horizontal rectangle by 0.036 meters to create the crossbar of the T-shaped object.
crossbar = horizontal_rect.extrude(0.036)

# Combine the main body and the crossbar to create the T-shaped object.
t_shaped_object = main_body.union(crossbar)

t_shaped_object.val().exportStl("MCTS.stl")