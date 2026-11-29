from cadquery import cq

# Step 1: Create a square-shaped base plate with specific dimensions.
_square_base = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.1125)

# Step 2: No need for this step as we have already extruded in step 1.

# Step 3: Create a small cylindrical hole in the center of the square.
cylindrical_hole = cq.Workplane("XY").circle(0.075).extrude(0.1125)

# Step 4: Subtract the cylindrical hole from the extruded square to form the final object.
result = _square_base - cylindrical_hole

# Export the result as an STL file
result.val().exportStl("Const.stl")