from cadquery import cq

# Define the main rectangle
rect = cq.Workplane("XY").rect(0.333015, 0.908225).extrude(0.006055)

# Define the cutout
cutout = cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055)

# Position the cutouts at each corner
cutout1 = cutout.translate((0, 0, 0))
cutout2 = cutout.translate((0.333015 - 0.090822, 0, 0))
cutout3 = cutout.translate((0, 0.908225 - 0.090822, 0))
cutout4 = cutout.translate((0.333015 - 0.090822, 0.908225 - 0.090822, 0))

# Subtract the cutouts from the main rectangle
result = rect - cutout1 - cutout2 - cutout3 - cutout4

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")