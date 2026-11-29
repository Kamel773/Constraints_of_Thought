from cadquery import cq

# Step 1: Create a square base plate with specified dimensions.
base_rect = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.0255)

# Step 2: Create a smaller empty rectangle in the center of the square.
small_rect = cq.Workplane("XY").rect(0.12, 0.24).extrude(0.0255)

# Step 3: Perform a subtraction operation to create the empty rectangle in the center.
result = base_rect - small_rect

# Export the result as an STL file.
result.val().exportStl("Const.stl")