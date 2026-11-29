from cadquery import cq

# Create a long, hollow cylinder
result = (cq.Workplane("XY").circle(3.92875).extrude(0.75) - cq.Workplane("XY").circle(0.392875).extrude(0.75))
# Extrude the cylinder along its length
result = result.faces("<Z").fillet(0.01)
# Cut a semi-circular shape from the middle of the cylinder
cut = (cq.Workplane("XY").circle(0.393275).extrude(0.1, both=True))
result = result.cut(cut)
# Rotate and position the cut to achieve the desired shape and orientation
result = result.rotate((0,0,1), (0,0,0), 45)
# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")