from cadquery import cq

cq = cq

# Step 1: Create a long and thin cylinder with a diameter of 0.02262 units and a height of 0.75 units
result = (cq.Workplane("XY").circle(0.02262 / 2).extrude(0.75))

# Step 2: Create three circular holes within the cylinder, each with a diameter of 0.015476 units
hole1 = (cq.Workplane("XY").circle(0.015476 / 2).extrude(0.75))
hole2 = (cq.Workplane("XY").circle(0.015476 / 2).extrude(0.75))
hole3 = (cq.Workplane("XY").circle(0.015476 / 2).extrude(0.75))

# Step 3: Position the three circular holes within the cylinder at the specified distances from the edges
result = (result - hole1.translate((0, 0, 0.75 - 0.004167)))
result = (result - hole2.translate((0, 0, 0.123228)))
result = (result - hole3.translate((0, 0, 0.06399)))

# Step 4: Finalize the assembly by applying the rotation and translation transformations to achieve the desired orientation in the CAD model
result = result.rotate((0, 0, 0), (0, 0, 1), 0).translate((0, 0, 0))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")