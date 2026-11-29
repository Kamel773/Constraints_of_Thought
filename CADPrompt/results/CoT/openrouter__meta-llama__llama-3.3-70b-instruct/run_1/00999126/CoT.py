from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.48234, 0.413495).extrude(0.0399)

# Create the right cutout
right_cutout = cq.Workplane("XY").rect(0.147465, 0.183609).translate((1.48234 - 0.147465 - 0.115044, 0))

# Create the left cutout
left_cutout = cq.Workplane("XY").rect(0.320737, 0.187173).translate((0.101171, 0))

# Subtract the cutouts from the base rectangle
result = result.faces("<Z").workplane().split(right_cutout).split(left_cutout)

# Adjust the entire object slightly in the X-axis and center it vertically
result = result.translate((0.008832, 0, 0.039009 / 2))

# Save the result as an STL file
result.val().exportStl("CoT.stl")