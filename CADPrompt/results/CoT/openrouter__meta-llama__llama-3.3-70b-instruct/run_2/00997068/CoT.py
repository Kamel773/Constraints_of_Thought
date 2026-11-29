from cadquery import cq

# Create a rectangle with the specified dimensions
rect = cq.Workplane("XY").rect(0.74801, 0.00875).extrude(0.03125)

# Calculate the position of the cutout
cutout_position = 0.01875

# Calculate the length of the cutout
cutout_length =0.00875 / 4

# Create the cutout
cutout = (cq.Workplane("XY")
           .rect(0.1625, cutout_length)
           .translate((cutout_position, 0, 0))
           .extrude(-0.03125))

# Subtract the cutout from the original rectangle
result = rect.cut(cutout)

# Save the result to an STL file
result.val().exportStl("CoT.stl")