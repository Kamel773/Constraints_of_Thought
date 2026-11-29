from cadquery import cq

# Step 1: Sketch an isosceles triangle with a base length of 0.150756 units and a height of 1.5 units
result = (cq.Workplane("XY")
           .moveTo(-0.075378, 0)
           .lineTo(0.075378, 0)
           .lineTo(0, 1.5)
           .close()
           )

# Step 2: Extrude the sketched isosceles triangle to a height of 0.188445 units
result = result.extrude(0.188445)

# Step 3: Position the resulting 3D triangular object in the desired location and orientation within the CAD workspace
result = result.translate((0, 0, 0))  # No translation needed, keeping at origin

# Export the result as an STL file
result.val().exportStl("MCTS.stl")