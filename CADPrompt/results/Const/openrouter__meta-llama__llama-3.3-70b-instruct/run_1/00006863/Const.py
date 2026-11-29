from cadquery import cq

# Create a rectangular base plate centered at the origin in the XY plane with specified dimensions.
result = cq.Workplane("XY").rect(0.66788, 0.75).extrude(0.32847)

# Save the output as an STL file
result.val().exportStl("Const.stl")