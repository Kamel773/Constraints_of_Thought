from cadquery import cq

# Define the dimensions of the rectangular base plate
length = 0.333015
width = 0.908225
height = 0.006055

cutout_length = 0.090822
cutout_width = 0.090822
cutout_height = 0.006055

# Create the rectangular base plate
rectangle = (cq.Workplane("XY")
               .rect(length, width)
               .extrude(height))

# Create the small square cutouts
cutout1 = (cq.Workplane("XY")
              .rect(cutout_length, cutout_width)
              .extrude(cutout_height))

cutout2 = (cq.Workplane("XY")
              .rect(cutout_length, cutout_width)
              .extrude(cutout_height))

cutout3 = (cq.Workplane("XY")
              .rect(cutout_length, cutout_width)
              .extrude(cutout_height))

cutout4 = (cq.Workplane("XY")
              .rect(cutout_length, cutout_width)
              .extrude(cutout_height))

# Position the cutouts at the corners of the rectangle
cutout1 = cutout1.translate((0, 0, 0))
cutout2 = cutout2.translate((width - cutout_length, 0, 0))
cutout3 = cutout3.translate((0, length - cutout_width, 0))
cutout4 = cutout4.translate((width - cutout_length, length - cutout_width, 0))

# Subtract the cutouts from the main rectangle to create the final object
result = rectangle - cutout1 - cutout2 - cutout3 - cutout4

# Export the result as an STL file
result.val().exportStl("Const.stl")