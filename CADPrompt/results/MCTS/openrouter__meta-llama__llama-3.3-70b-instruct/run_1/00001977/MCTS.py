from cadquery import cq

# Step 1: Sketch a right triangle with a base of0.20312 units and a height of 0.20312units in the X-Y plane.
triangle = cq.Workplane("XY").lineTo(0.20312, 0).lineTo(0, 0.20312).close()

# Step 2: Extrude the sketched right triangle to a height of0.75units in the Z-direction.
result = triangle.extrude(0.75)

# Step 3: Rotate the resulting 3D object by -90 degrees around the Y-axis to achieve the desired orientation.
result = result.rotateAboutCenter((0,1, 0), -90)

# Step 4: Position the rotated object at the desired location in the coordinate system to finalize the model.
# Since no specific location is mentioned, we'll leave it at the origin.
result = result.val().exportStl("MCTS.stl")