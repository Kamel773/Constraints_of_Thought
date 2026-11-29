from cadquery import cq

cq = cq
# Sketch the cross-section for the first half of the pipe
result = (cq.Workplane("XY")
           .circle(0.1660715).extrude(0.242143)
           )
# Sketch the cross-section for the second half of the pipe
result = (result.faces("<Z")
           .workplane()
           .circle(0.3642855).extrude(0.321568)
           )
# Save the output as an STL file
result.val().exportStl("ToT.stl")