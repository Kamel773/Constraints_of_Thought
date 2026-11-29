from cadquery import cq

# Create a new CadQuery assembly
plate = cq.Workplane("XY").rect(1.49973, 0.16071).extrude(0.05357)

# Fillet the edges of the plate
plate = plate.edges(">|Z").fillet(0.080357/2)

# Create two holes near the center of the semi-circular ends
plate = plate.faces("+Z").holes(0.080357/2, (1.49973/2- 0.080357/2), (0.16071/2-0.05357/2))
plate = plate.faces("+Z").holes(0.080357/2, (1.49973/2- 0.080357/2), (-0.16071/2+0.05357/2))

# Save the output as an STL file
plate.val().exportStl("CoT_RS.stl")