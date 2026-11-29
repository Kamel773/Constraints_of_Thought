from cadquery import cq

# Create a new CadQuery assembly
pipe = cq.Workplane("XY").circle(0.35124).extrude(0.75)

# Create the outer circle for the flange
flange = cq.Workplane("XY").circle(0.4125).extrude(0.01125)

# Subtract the inner circle from the outer circle to create the hollow pipe
result = pipe.cut(flange)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")