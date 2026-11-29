from cadquery import cq

# Step 1: Sketch an equilateral triangle with each side measuring 0.929516 units, pointing downwards.
result = cq.Workplane("XY").polygon(3, 0.929516)

# Step 2: Cut out a semicircle from the bottom corner of the triangle with a diameter of approximately 0.619677 units.
result = result.edges("<Z").fillet(0.619677/2)

# Step 3: Extrude the modified sketch to a height of 0.3 units to create a 3D object.
result = result.extrude(0.3)

# Step 4: Finalize the 3D object by ensuring all dimensions and features are accurately defined and properly aligned.
result.val().exportStl("MCTS.stl")