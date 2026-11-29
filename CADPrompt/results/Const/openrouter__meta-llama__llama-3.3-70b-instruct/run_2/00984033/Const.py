from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.5
width = 0.017559
height = 0.546823
plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Define the diameter of the circular holes.
hole_diameter = 0.301003

# Step 3: Position the first hole near the top left corner of the rectangle.
hole1_x = 0.446488
hole1_y = 0.050167

# Step 4: Calculate the spacing between subsequent holes along the rectangle's length.
hole_spacing = hole_diameter + 0.050167

# Step 5: Position the second and third holes symmetrically along the length of the rectangle.
hole2_x = hole1_x + hole_spacing
hole3_x = hole2_x + hole_spacing
hole2_y = hole1_y
hole3_y = hole1_y

# Step 6: Cut out the three circular holes from the rectangle.
result = (plate
     .faces("+Z").workplane().center(hole1_x, hole1_y).hole(hole_diameter)
     .faces("+Z").workplane().center(hole2_x, hole2_y).hole(hole_diameter)
     .faces("+Z").workplane().center(hole3_x, hole3_y).hole(hole_diameter)
    )

# Step 7: Rotate the final part 180 degrees around the Z-axis for correct orientation.
final_result = result.rotate((0, 0, 0), (0, 0, 1), 180)

# Export the final result as an STL file.
final_result.val().exportStl("Const.stl")