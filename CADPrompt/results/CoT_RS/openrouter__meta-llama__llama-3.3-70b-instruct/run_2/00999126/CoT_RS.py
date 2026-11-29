from cadquery import cq

# Create a new CadQuery assembly
result = None

# Define the base rectangle dimensions
length = 1.48234
width = 0.413495
height =0.03909

# Define the right cutout dimensions and position
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_position =0.11544

# Define the left cutout dimensions and position
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_position =0.101171

# Create the base rectangle
base_rect = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the right cutout
right_cutout = cq.Workplane("XY").rect(right_cutout_length, right_cutout_width).translate((length - right_cutout_position - right_cutout_length / 2, -width / 2, 0)).extrude(height)

# Create the left cutout
left_cutout = cq.Workplane("XY").rect(left_cutout_length, left_cutout_width).translate((-length / 2 + left_cutout_position + left_cutout_length / 2, -width / 2, 0)).extrude(height)

# Cut out the right and left cutouts from the base rectangle
result = base_rect.cut(right_cutout).cut(left_cutout)

# Adjust the entire object slightly in the X-axis and center it vertically
result = result.translate((0.008832,0, height / 2))

# Export the result to an STL file
result.val().exportStl("CoT_RS.stl")