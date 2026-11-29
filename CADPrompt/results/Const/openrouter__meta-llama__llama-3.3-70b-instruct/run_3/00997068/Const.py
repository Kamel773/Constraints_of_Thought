from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 0.00875
width = 0.74801
height = 0.03125

# Step 2: Extrude the rectangular sketch to form the base object.
base_object = (cq.Workplane("XY")
                 .rect(length, width)
                 .extrude(height))

# Step 3: Define the dimensions of the small rectangular cutout.
cutout_width = 0.1625
cutout_height = 0.0125

# Step 4: Position the cutout 0.01875 units from the left edge of the rectangle and approximately 1/4th the length of the original shape from the bottom.
cutout_x = 0.01875
cutout_y = (length * 0.75)
cutout_z = 0

# Step 5: Create the small rectangular cutout.
cutout = (cq.Workplane("XY")
           .rect(cutout_width, cutout_height)
           .translate((cutout_x, width - cutout_y, cutout_z))
           .extrude(height))

# Step 6: Subtract the cutout from the base object to form the final shape.
result = base_object - cutout

# Export the result as an STL file
result.val().exportStl("Const.stl")