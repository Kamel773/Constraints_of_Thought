from cadquery import cq

# Step 1: Create a rectangular base plate for the L shape.
length = 0.75
width = 0.75
height = 0.1875
base_plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Define the L shape by creating two rectangles and applying a Boolean union.
rect1_length = 0.375
rect1_width = 0.75
rect1_height = 0.1875
rect2_length = 0.75
rect2_width = 0.375
rect2_height = 0.1875
rect1 = cq.Workplane("XY").rect(rect1_length, rect1_width).extrude(rect1_height)
rect2 = cq.Workplane("XY").rect(rect2_length, rect2_width).extrude(rect2_height).translate((rect1_length, 0, 0))
L_shape = rect1.union(rect2)

# Step 3: Extrude the L shape to create the 3D object.
extrude_height = 0.1875
result = L_shape
result.val().exportStl("Const.stl")