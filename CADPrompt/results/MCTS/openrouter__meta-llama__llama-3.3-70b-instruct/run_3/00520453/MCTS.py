from cadquery import cq

# Step 1: Sketch an isosceles triangle with a base length of 0.95149 units and a height of 0.15482 units.
triangle = cq.Workplane('XY').moveTo(0, 0.15482).lineTo(-0.475745, -0.15482).lineTo(0.475745, -0.15482).close()

# Step 2: Extrude the sketched isosceles triangle by 0.11183 units to form a 3D object.
result = triangle.extrude(0.11183)

# Step 3: Position the 3D object in the desired orientation and location within the CAD environment.
# Since no specific orientation or location is given, we will leave it at the default position.

# Save the result as an STL file
result.val().exportStl("MCTS.stl")