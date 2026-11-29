
from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane()

# Create a hollow cylinder
hollow_cylinder = (cq.Workplane("XY")
                     .circle(0.428571, forConstruction=True)
                     .circle(0.267857)
                     .extrude(0.75)
                     .faces("<Z")
                     .fillet(0.01))

# Add the hollow cylinder to the assembly
result = hollow_cylinder

# Save the result as an STL file
result.val().exportStl("CoT.stl")
