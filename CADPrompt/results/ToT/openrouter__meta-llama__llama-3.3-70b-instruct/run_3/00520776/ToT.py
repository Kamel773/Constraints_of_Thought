from cadquery import cq

cq = cq
# Create a new CAD query object
result = (cq.Workplane("XY")
           # Draw the outer circle and perform a positive extrusion to form the cylinder
           .circle(1.5 / 2).extrude(0.381001)
           # Draw a smaller circle within the center of the outer circle
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .circle(0.060198 / 2).cutThruAll())

tot = result.val()
# Export the result as an STL file named "ToT.stl"
tot.exportStl("ToT.stl")