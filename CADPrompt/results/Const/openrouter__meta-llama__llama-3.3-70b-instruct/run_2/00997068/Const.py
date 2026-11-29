from cadquery import cq

# Define the dimensions of the rectangular base plate
length = 0.00875
width = 0.74801
height = 0.03125

cutout_width = 0.1625
cutout_height = 0.0125
cutout_x = 0.01875
cutout_y = (length * 0.75)
cutout_z = 0

# Create the rectangular base plate
base_plate = cq.Workplane("XY").rect(width, length).extrude(height)

# Create the small rectangular cutout
cutout = (cq.Workplane("XY")
              .rect(cutout_width, cutout_height)
              .translate((cutout_x, cutout_y, cutout_z))
              .extrude(-cutout_height))

# Subtract the cutout from the base object to form the final shape
result = base_plate.cut(cutout)

# Export the result as an STL file
result.val().exportStl("Const.stl")