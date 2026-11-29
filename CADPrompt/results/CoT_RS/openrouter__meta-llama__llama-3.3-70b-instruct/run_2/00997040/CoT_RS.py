from cadquery import cq

cq = cq
# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75,0.0018).extrude(0.84)
# Create the second rectangle and add it to the result using union method
result = result.union(cq.Workplane("XY").rect(0.021, 0.021).translate((0.75-0.021/2, 0.0018/2)).extrude(0.84))
# Create the third rectangle and add it to the result using union method
result = result.union(cq.Workplane("XY").rect(0.0192, 0.0192).translate((0.75-0.021/2, 0.0018 +0.021/2)).extrude(0.84))
# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")