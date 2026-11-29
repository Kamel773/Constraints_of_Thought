from cadquery import cq

# Define the parameters
height1 = 0.242143
height2 = 0.321568
hole_diameter1 = 0.332143
hole_diameter2=0.728571

# Sketch the cross-section for the first half of the pipe
pipe1 = (cq.Workplane('XY').circle(hole_diameter1/2).extrude(height1))

# Sketch the cross-section for the second half of the pipe
pipe2 = (cq.Workplane('XY').circle(hole_diameter2/2).extrude(height2))

# Combine the two halves of the pipe
result = pipe1.union(pipe2.translate((0,0,height1)))

# Save the result as an STL file
result.val().exportStl('CoT_RS.stl')