from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.48234, 0.413495).extrude(0.039009)

# Cut out the right rectangular cutout
result = result.faces("+Z").workplane().rect(0.183609,0.147465).cutThruAll()
result = result.translate((0.413495 - 0.183609 / 2 - 0.115044, 0, 0))

# Cut out the left rectangular cutout
result = result.faces("+Z").workplane().rect(0.187173,0.320737).cutThruAll()
result = result.translate((-0.413495 + 0.187173/ 2 + 0.101171, 0, 0))

# Adjust the entire object slightly in the X-axis and center it vertically
result = result.translate((0.008832, 0, 0.039009 / 2))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")