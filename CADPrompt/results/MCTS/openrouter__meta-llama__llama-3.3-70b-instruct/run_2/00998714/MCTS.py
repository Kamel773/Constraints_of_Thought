from cadquery import cq

# Step 1: Sketch an equilateral triangle with each side measuring 0.929516 units, pointing downwards.
result = cq.Workplane("XY").polygon(3, 0.929516).extrude(0.01)

# Step 2: Fillet the edges of the triangle with a radius of 0.619677/2 units.
result = result.edges('#{}').fillet(0.619677/2)

# Step 3: Extrude the modified sketch to a height of 0.3 units to create a 3D object.
result = result.extrude(0.3)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")