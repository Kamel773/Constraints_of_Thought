from cadquery import cq

cq = cq
# Create a hollow cylinder
result = (cq.Workplane("XY").circle(0.3513375).extrude(0.75).faces("<Z").fillet(0.049281)).cut((cq.Workplane("XY").rect(0.702675, 0.75).extrude(0.702675).translate((0, 0, -0.375))))
result = result.val().exportStl("CoT.stl")