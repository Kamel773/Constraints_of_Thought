from cadquery import cq

# Step 1: Sketch a right triangle with a base length of 1.04094 units and a height of 0.465517 units on the X-Y plane.
triangle = cq.Workplane("XY").polygon(3, 1.04094, False)

# Step 2: Extrude the sketched right triangle by 0.75 units in the positive Z-direction to form a 3D object.
result = triangle.extrude(0.75)

# Step 3 & 4: Position the resulting 3D object at the origin of the coordinate system for final alignment and align the 3D object with the global coordinate system.
# Since we started with the XY plane and extruded along Z, our object is already aligned and positioned at the origin.
result = result.val().exportStl("MCTS.stl")