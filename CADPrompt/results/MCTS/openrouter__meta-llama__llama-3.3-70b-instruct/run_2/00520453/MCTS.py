from cadquery import cq

# Step 1: Sketch an isosceles triangle with a base length of 0.95149 units and a height of 0.15482 units.
wp = cq.Workplane("XY")
triangle = wp.moveTo(-0.475745, 0).lineTo(0.475745, 0).lineTo(0, 0.15482).close()

# Step 2: Extrude the sketched isosceles triangle by 0.11183 units to form a 3D object.
result = triangle.extrude(0.11183)

# Step 3: Position the 3D object to be centered at the origin for final alignment.
result = result.translate((0, 0, -0.055915))

# Save the result as an STL file
result.val().exportStl("MCTS.stl")