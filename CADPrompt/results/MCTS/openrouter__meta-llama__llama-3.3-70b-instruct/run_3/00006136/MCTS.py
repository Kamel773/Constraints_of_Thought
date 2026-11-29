from cadquery import cq

# Step 1: Sketch a right triangle with a base length of 1.04094 units and a height of 0.465517 units.
triangle = cq.Workplane("XY").moveTo(0, 0).lineTo(1.04094, 0).lineTo(0, 0.465517).close()

# Step 2: Extrude the sketched right triangle by 0.75 units to form a 3D object.
result = triangle.extrude(0.75)

# Step 3: Position the 3D object in the desired orientation and location within the CAD environment.
# For simplicity, we'll just use the default position and orientation.
final_result = result

# Export the result as an STL file
final_result.val().exportStl("MCTS.stl")