from cadquery import cq

# Step 1: Sketch an isosceles triangle with a base length of 0.150756 units and a height of 1.5 units
triangle = cq.Sketch()
dd = 0.075378
triangle.segment((0, 0), (dd, 0))
triangle.segment((dd, 0), (0, 1.5))
triangle.segment((0, 1.5), (-dd, 0))
triangle.close()

# Step 2: Extrude the sketched isosceles triangle to a height of 0.188445 units
result = cq.Workplane("XY").add(triangle).extrude(0.188445)

# Step 3: Position the extruded triangular object in a standard orientation
result = result.faces("<Z").fillet(0.01)

# Export the result as an STL file
result.val().exportStl("MCTS.stl")