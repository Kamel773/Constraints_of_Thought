from cadquery import cq

# Step 1: Create the base rectangle and extrude it
def create_base_rectangle():
    rect = cq.Workplane("XY").rect(1.5, 0.55102).extrude(0.08347)
    return rect

# Step 2: Create the two squares with specified dimensions
def create_squares():
    # Calculate the dimensions of the squares based on the given requirements
    right_square_side = 0.438776
    left_square_side = (right_square_side ** 2 * 0.25) ** 0.5
    right_square_height = 0.280162
    left_square_height = right_square_height / 2

    # Create the squares
    right_square = cq.Workplane("XY").rect(right_square_side, right_square_side).extrude(right_square_height)
    left_square = cq.Workplane("XY").rect(left_square_side, left_square_side).extrude(left_square_height)
    return right_square, left_square

# Step 3: Position the squares on the left and right sides of the rectangle
def position_squares(rect, right_square, left_square):
    # Calculate the positions of the squares
    rect_center_x = 0.75  # Center of the rectangle along the X-axis
    rect_center_y = 0.27551  # Center of the rectangle along the Y-axis
    right_square_pos_x = rect_center_x + (1.5 / 2) - (0.438776 / 2)
    left_square_pos_x = rect_center_x - (1.5 / 2) + (0.331633 / 2)

    # Position the squares
    positioned_right_square = right_square.translate((right_square_pos_x, rect_center_y, 0))
    positioned_left_square = left_square.translate((left_square_pos_x, rect_center_y, 0))
    return positioned_right_square, positioned_left_square

# Step 4: Combine the extruded rectangle and the positioned squares into a single 3D model
def create_model():
    rect = create_base_rectangle()
    right_square, left_square = create_squares()
    positioned_right_square, positioned_left_square = position_squares(rect, right_square, left_square)
    model = rect.union(positioned_right_square).union(positioned_left_square)
    return model

model = create_model()
result = model.val().exportStl("MCTS.stl")