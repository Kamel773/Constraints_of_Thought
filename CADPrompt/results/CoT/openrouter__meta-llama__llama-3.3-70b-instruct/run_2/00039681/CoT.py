from cadquery import cq

# Create a new CadQuery assembly
pipe = cq.Workplane('XY').circle(0.166071 / 2).extrude(0.242143)

# Create the second half of the pipe with the larger hole diameter
pipe = pipe.faces('>Z').workplane().circle(0.364285 / 2).extrude(0.321568)

# Save the output as an STL file
pipe.val().exportStl('CoT.stl')