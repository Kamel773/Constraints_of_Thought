from cadquery import cq

cq = cq
# Create the first cylinder
result = (cq.Workplane("XY")
           .circle(0.1249725)
           .extrude(0.75)
       )
# Create the second cylinder and translate it along the Z-axis
result2 = (cq.Workplane("XY")
            .circle(0.1249725)
            .extrude(0.75)
            .translate((0, 0, 0.125404))
           )
# Subtract the second cylinder from the first to form a crescent shape
final_result = result.cut(result2)
# Translate the resulting shape by half the width in the negative Y direction to center it
final_result = final_result.translate((0, -0.375, 0))
# Save the output as an STL file
final_result.val().exportStl("CoT_RS.stl")