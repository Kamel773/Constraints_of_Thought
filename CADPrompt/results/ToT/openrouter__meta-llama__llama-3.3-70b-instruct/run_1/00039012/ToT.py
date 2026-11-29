from cadquery import cq

cq = cq
# Create a workplane at z=0
result = cq.Workplane("XY").circle(0.41074).extrude(0.75)
# Create the outer circle with a diameter of 0.825 inches and subtract it from the result
result = result.faces("<Z").circle(0.4125).extrude(-0.01125)
# Save the result as an STL file
result.val().exportStl("ToT.stl")