from cadquery import cq

# Define the main rectangle
rect = cq.Workplane("XY").rect(0.333015, 0.908225).extrude(0.006055)

# Define the cutout size
cutout_size = 0.090822

# Create the cutouts at each corner
cutout1 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(0.006055)
cutout1 = cutout1.translate((0, 0, 0))

cutout2 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(0.006055)
cutout2 = cutout2.translate((0.333015 - cutout_size, 0, 0))

cutout3 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(0.006055)
cutout3 = cutout3.translate((0.333015 - cutout_size, 0.908225 - cutout_size, 0))

cutout4 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(0.006055)
cutout4 = cutout4.translate((0, 0.908225 - cutout_size, 0))

# Subtract the cutouts from the main rectangle
result = rect - cutout1 - cutout2 - cutout3 - cutout4

# Save the result as an STL file
result.val().exportStl("CoT.stl")