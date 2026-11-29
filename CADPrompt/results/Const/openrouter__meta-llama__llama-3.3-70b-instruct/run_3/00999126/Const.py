from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.48234
width = 0.413495
height = 0.039009
base_plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Define the right rectangular cutout with specified dimensions and position.
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_position = 0.115044
right_cutout = cq.Workplane("XY").rect(right_cutout_length, right_cutout_width).translate((length - right_cutout_position - right_cutout_length, 0)).extrude(height)

# Step 3: Define the left rectangular cutout with specified dimensions and position, ensuring it is three times longer than the right cutout.
left_cutout_length = 3 * right_cutout_length
left_cutout_width = 0.187173
left_cutout_position = 0.101171
left_cutout = cq.Workplane("XY").rect(left_cutout_length, left_cutout_width).translate((-left_cutout_position, 0)).extrude(height)

# Step 4: Subtract the right and left cutouts from the base plate to create the sketch.
sketch = base_plate - right_cutout - left_cutout

# Step 5: No need to extrude again as base_plate is already extruded.
object = sketch

# Step 6: Adjust the entire object slightly in the X-axis by the specified amount.
object = object.translate((0.008832, 0, 0))

# Step 7: Center the object vertically by translating it half the height upwards.
object = object.translate((0, 0, height/2))

# Save the object as an STL file.
object.val().exportStl("Const.stl")