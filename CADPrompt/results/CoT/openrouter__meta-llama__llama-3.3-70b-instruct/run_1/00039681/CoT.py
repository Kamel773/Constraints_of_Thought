from cadquery import cq

cq = cq
# Create a new CadQuery assembly
result = cq.Workplane("XY").circle(0.166071 / 2).extrude(0.242143)
# Create the second half of the pipe with the larger hole diameter
result = result.faces("<Z").workplane().circle(0.364285 / 2).extrude(0.321568)
# Save the result as an STL file
result.val().exportStl("CoT.stl")