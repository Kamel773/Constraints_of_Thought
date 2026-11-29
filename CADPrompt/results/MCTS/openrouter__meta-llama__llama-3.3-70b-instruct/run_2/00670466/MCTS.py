from cadquery import Assembly, Color, cq

# Step 1: Sketch an isosceles triangle with a base length of 0.150756 units and a height of 1.5 units
triangle = cq.Workplane("XY").moveTo(0, -0.075378).lineTo(0.075378, 0.75).lineTo(-0.075378, 0.75).close()

# Step 2: Extrude the sketched triangle to a height of 0.188445 units to form a three-dimensional object
triangle_extruded = triangle.extrude(0.188445)

# Step 3: Align the extruded triangle with the coordinate system to ensure accurate positioning and orientation in 3D space
triangle_aligned = triangle_extruded

# Export the result as an STL file
triangle_aligned.val().exportStl("MCTS.stl")