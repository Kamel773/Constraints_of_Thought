from cadquery import cq

cq = cq

# Create a sketch for the first half of the pipe with the smaller hole diameter
pipe1 = (cq.Workplane('XY').circle(0.166071).extrude(0.242143))

# Create a sketch for the second half of the pipe with the larger hole diameter
pipe2 = (cq.Workplane('XY').circle(0.3642855).extrude(0.321568))

# Combine the two pipes
result = pipe1.union(pipe2.translate((0,0,0.242143)))

# Save the result as an STL file
result.val().exportStl('CoT.stl')