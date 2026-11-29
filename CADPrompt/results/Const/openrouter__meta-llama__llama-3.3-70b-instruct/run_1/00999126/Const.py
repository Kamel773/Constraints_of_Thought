from cadquery import cq

# Define the dimensions
length = 1.48234
width = 0.413495
height = 0.039009
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_position = 0.115044
left_cutout_length = 3 * right_cutout_length
left_cutout_width = 0.187173
left_cutout_position = 0.101171

# Create the base plate
base_plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the right cutout
right_cutout = cq.Workplane("XY").rect(right_cutout_length, right_cutout_width).translate((length - right_cutout_position - right_cutout_length, -width/2 + right_cutout_width/2, 0)).extrude(height)

# Create the left cutout
left_cutout = cq.Workplane("XY").rect(left_cutout_length, left_cutout_width).translate((left_cutout_position, -width/2 + left_cutout_width/2, 0)).extrude(height)

# Subtract the cutouts from the base plate
result = base_plate.cut(right_cutout).cut(left_cutout)

# Adjust the object in the X-axis and center it vertically
result = result.translate((0.008832, 0, height/2))

# Export the result as an STL file
result.val().exportStl("Const.stl")