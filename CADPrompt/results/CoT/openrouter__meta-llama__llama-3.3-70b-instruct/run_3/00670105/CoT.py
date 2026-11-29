from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY')

# Define the points of the pentagonal shape
p1= (0, 0)
p2 = (0.477273, 0)
p3 = (0.477273 + 0.204545 / 2, 0.2727275)
p4 = (0.477273/ 2 - 0.204545 / 2, 0.2727275)
p5 = (0, 0.2727275)

# Create the pentagonal shape
pentagon = result.moveTo(p1[0], p1[1]).lineTo(p2[0], p2[1]).lineTo(p3[0], p3[1]).lineTo(p4[0], p4[1]).lineTo(p5[0], p5[1]).close().extrude(0.75)

# Save the result to an STL file
pentagon.val().exportStl('CoT.stl')