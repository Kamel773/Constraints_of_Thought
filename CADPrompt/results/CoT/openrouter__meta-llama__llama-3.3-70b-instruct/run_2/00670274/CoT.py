from cadquery import cq

# Define the main rectangle
rect = cq.Workplane("XY").rect(0.333015, 0.908225).extrude(0.006055)

# Define the cutout size
cutout_size = 0.090822

# Define the cutouts at each corner
cutout1 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(0.006055).translate((0, 0, 0))
cutout2 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(0.006055).translate((0.333015 - cutout_size, 0, 0))
cutout3 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(0.006055).translate((0, 0.908225 - cutout_size, 0))
cutout4 = cq.Workplane("XY").rect(cutout_size, cutout_size).extrude(0.006055).translate((0.333015 - cutout_size, 0.908225 - cutout_size, 0))

# Subtract the cutouts from the main rectangle
result = rect - cutout1 - cutout2 - cutout3 - cutout4

# Save the result to an STL file
result.val().exportStl("CoT.stl")