from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY")

# Create a sketch of an isosceles trapezium
trap = (cq.Workplane("XY").moveTo(-0.15, 0.1875).lineTo(0.15, 0.1875).lineTo(0.1125, 0).lineTo(-0.1125, 0).close())

# Extrude the trapezium by 0.75 units to form the prism
prism = trap.extrude(0.75)

# Save the result as an STL file
result = prism.val().exportStl("CoT.stl")