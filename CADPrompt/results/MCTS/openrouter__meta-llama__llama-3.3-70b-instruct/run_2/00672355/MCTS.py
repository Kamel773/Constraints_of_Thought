from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.95 units as the base of the cylindrical object.
result = cq.Workplane("XY").circle(0.475).extrude(0.475)

# Step 2: Extrude the circle sketch vertically to form a cylinder with a height of 0.475 units.
# This step is already completed in Step 1.

# Step 3: Sketch a thin rectangle with a width of 0.76 units and a length of 0.7 units centered on the top surface of the cylinder.
rectangle = cq.Workplane("XY").rect(0.76, 0.7).extrude(0.0275)

# Combine the cylinder and the rectangle
combined = result.faces("<Z").workplane().center(0, 0).rect(0.76/2, 0.7/2).extrude(0.2375)

# Save the output as an STL file
combined.val().exportStl("MCTS.stl")