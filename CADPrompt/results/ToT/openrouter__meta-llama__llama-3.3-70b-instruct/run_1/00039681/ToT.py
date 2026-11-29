from cadquery import cq

cq = cq
# Define the parameters
height1 = 0.242143
height2 = 0.321568
hole_diameter1 = 0.332143
hole_diameter2 = 0.728571
# Sketch the cross-section for the first half of the pipe
result = (cq.Workplane("XY")
           .circle(hole_diameter1 / 2)
           .extrude(height1)
           # Sketch the cross-section for the second half of the pipe
           .workplane(offset=height1)
           .circle(hole_diameter2 / 2)
           .extrude(height2)
           )
# Save the output as an STL file
result.val().exportStl("ToT.stl")