from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect = cq.Workplane("XY").rect(0.75, 0.5)

# Step 2: Define the dimensions of the square cutout.
cutout_size = 0.25

# Step 3: Position the square cutout within the rectangle.
cutout_center_x = 0.75 / 2
rect_top_edge = 0.5 / 2
cutout_top_edge = rect_top_edge
rect_center_y = 0.5 / 2
cutout_bottom_edge = rect_center_y + cutout_size / 2
cutout_center_y = rect_center_y - cutout_size / 2

# Step 4: Create the square cutout in the rectangular base plate.
rect = rect.extrude(0.1)  # extrude the rectangle to create a solid
CutOut = cq.Workplane("XY").rect(cutout_size, cutout_size).translate((cutout_center_x - cutout_size / 2, cutout_center_y - cutout_size / 2, 0)).extrude(0.1)  # create the cutout
final_object = rect - CutOut  # subtract the cutout from the rectangle

# Export the final object as an STL file
final_object.val().exportStl("Const.stl")