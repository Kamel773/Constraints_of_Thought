from cadquery import cq

# Create a new CadQuery assembly
L_bracket = cq.Workplane("XY").rect(0.75, 0.015).extrude(0.3)

# Create the top extension
L_bracket = L_bracket.faces("+Z").workplane().rect(0.15, 0.015).extrude(0.015)

# Save the object to an STL file
L_bracket.val().exportStl("CoT_RS.stl")