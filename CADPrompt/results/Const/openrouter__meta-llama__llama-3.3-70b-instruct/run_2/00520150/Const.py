from cadquery import cq

# Step 1: Create a rectangular base plate for the L shape.
length = 0.75
width = 0.75
height = 0.1875

# Step 2: Define the L shape by creating two rectangles.
rect1_length = 0.75
rect1_width = 0.1875
rect2_length = 0.75
rect2_width = 0.5625

# Step 3: Position the two rectangles to form the L shape.
rect1 = cq.Workplane("XY").rect(rect1_length, rect1_width).extrude(height)
rect2 = cq.Workplane("XY").rect(rect2_length, rect2_width).extrude(height).translate((0, rect1_width, 0))

# Step 4: Combine the two rectangles to form the L shape and extrude it.
L_shape = rect1.union(rect2)
result = L_shape
result.val().exportStl("Const.stl")