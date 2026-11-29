from cadquery import Assembly, Workplane

# Create a new CadQuery assembly
result = Assembly()

# Create a cylinder with a height of 1.5 units and a radius of 0.014425 units
cylinder = Workplane("XY").circle(0.014425).extrude(1.5)

# Add the cylinder to the assembly
result = result.add(cylinder)

# Save the result to an STL file
cylinder.val().exportStl("CoT_RS.stl")