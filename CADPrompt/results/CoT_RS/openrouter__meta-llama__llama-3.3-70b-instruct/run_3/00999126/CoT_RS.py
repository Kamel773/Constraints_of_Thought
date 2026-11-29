from cadquery import cq

# Create a new CadQuery object
result = cq.Workplane("XY").rect(1.48234, 0.413495).extrude(0.039009)

# Create the right cutout
right_cutout = cq.Workplane("XY").rect(0.147465, 0.183609).translate((1.48234 - 0.147465 - 0.115044, 0))

# Create the left cutout
left_cutout = cq.Workplane("XY").rect(0.320737, 0.187173).translate((-0.101171, 0))

# Cut out the right and left cutouts from the base rectangle
result = result.cut(right_cutout.extrude(0.039009)).cut(left_cutout.extrude(0.039009))

# Adjust the entire object slightly in the X-axis and center it vertically
result = result.translate((0.008832, 0, 0.039009 / 2))

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")