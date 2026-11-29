from cadquery import cq

# Create a cylinder
result = (cq.Workplane("XY").cylinder(0.468766, 0.65929)
                 # Create a rectangular prism
                .workplane(offset=0.468766).rect(1.5, 0.1875).extrude(0.075))

# Save the result as an STL file
result.val().exportStl("CoT.stl")