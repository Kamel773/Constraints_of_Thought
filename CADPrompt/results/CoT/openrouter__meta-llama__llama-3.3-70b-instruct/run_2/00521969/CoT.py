from cadquery import cq

# Create a new CadQuery assembly
result = (cq.Workplane("XY")
           .rect(0.74999, 0.73843)
           .extrude(0.11078)  # extrude first to create a solid
           .fillet(0.038))  # then perform fillet operation

# Save the result to an STL file
result.val().exportStl("CoT.stl")