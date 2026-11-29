from cadquery import cq

# Create a new CadQuery object
L_shaped_object = (cq.Workplane("XY").rect(0.75, 0.75).extrude(0.1875) 
                    .union(cq.Workplane("XY").rect(0.75, 0.1875).translate((0, 0.75, 0)).extrude(0.1875)))

# Save the object to an STL file
L_shaped_object.val().exportStl("CoT_RS.stl")