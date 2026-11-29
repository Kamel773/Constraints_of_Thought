from cadquery import cq

# Step 1: Create a rectangular prism with specified dimensions.
length = 0.75
width = 0.28043
height = 0.02045
prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Define the dimensions of the smaller rectangular cut-out.
cut_length = 0.318403
cut_width = 0.157741

# Step 3: Position the cut-out centered along the length and offset above the width midpoint.
cut_center_x = length / 2
cut_center_y = width / 2 + 0.021963

# Step 4: Create the smaller rectangular cut-out within the larger prism.
cut_out = (cq.Workplane("XY")
              .rect(cut_length, cut_width)
              .extrude(height)
              .translate((cut_center_x - cut_length/2, cut_center_y - cut_width/2, 0)))

# Step 5: Perform a Boolean subtraction to remove the cut-out from the prism.
result = prism - cut_out

# Step 6: Rotate the entire part by -90 degrees around the x-axis.
rotated_result = result.rotate((1, 0, 0), (0, 0, 0), -90)

# Step 7: Adjust the position of the rotated part for proper alignment and centering.
final_result = rotated_result.translate((0, -width/2, -height/2))

# Export the final result as an STL file.
final_result.val().exportStl("Const.stl")