from cadquery import cq

cq = cq.CQ()
# Create the first cylinder
result = cq.cylinder(0.249945 / 2, 0.75).translate((0, 0, 0))
# Create the second cylinder and subtract it from the first
crescent = result - cq.cylinder(0.249945 / 2, 0.75).translate((0, 0, 0.125404))
# Translate the resulting shape to center it
crescent = crescent.translate((0, -0.75 / 2, 0))
# Save the result to an STL file
crescent.val().exportStl("CoT_RS.stl")