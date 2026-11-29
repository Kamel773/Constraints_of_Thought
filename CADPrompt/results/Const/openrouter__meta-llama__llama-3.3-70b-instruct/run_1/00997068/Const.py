from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 0.00875
width = 0.74801
height = 0.03125

# Step 2: Extrude the rectangular sketch to form the base object.
rect_sketch = cq.Workplane("XY").rect(length, width)
extuded_shape = rect_sketch.extrude(height)

# Step 3: Define the dimensions and position of the small rectangular cutout.
cutout_width = 0.1625
cutout_height = height  # Changed to match the height of the extruded shape
cutout_distance_from_left = 0.01875

# Step 4: Calculate the position of the cutout along the length of the original rectangle, approximately 1/4th from the right edge.
cutout_distance_from_right = (length - cutout_width) / 4

# Step 5: Create the small rectangular cutout at the calculated position.
cutout = (cq.Workplane("XY")
              .rect(cutout_width, cutout_height)
              .extrude(height)  # Extrude the cutout to match the height of the base object
              .translate((cutout_distance_from_left, width - cutout_distance_from_right - cutout_width / 2, 0)))  # Adjusted translation to center the cutout

# Step 6: Subtract the cutout from the base object to form the final shape.
final_shape = extuded_shape - cutout

# Export the final shape as an STL file.
final_shape.val().exportStl("Const.stl")