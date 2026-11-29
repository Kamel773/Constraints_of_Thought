from cadquery import cq

# Step 1: Create a thin rectangular base for the side profile and extrude it to create a 3D solid.
rect_length = 0.75
rect_height = 0.0018
rect = cq.Workplane('XY').rect(rect_length, rect_height).extrude(0.1)

# Step 2: Sketch a square on top of the rectangle with half the width of the rectangle and extrude it to create a 3D solid.
square_side_length = 0.021
square = cq.Workplane('XY').moveTo(rect_length / 2 - square_side_length / 2, 0).rect(square_side_length, square_side_length).extrude(0.1)

# Step 3: Add another square above the first square, slightly smaller in size, and extrude it to create a 3D solid.
smaller_square_side_length = 0.0192
smaller_square = cq.Workplane('XY').moveTo(rect_length / 2 - smaller_square_side_length / 2, square_side_length).rect(smaller_square_side_length, smaller_square_side_length).extrude(0.1)

# Step 4: Close the sketch to form a single, connected shape by unioning the 3D solids.
profile = rect.union(square).union(smaller_square)

# Step 5: Extrude the side profile to a specified depth to create the 3D object.
extursion_depth = 0.84
result = profile

# Save the result as an STL file.
result.val().exportStl("Const.stl")