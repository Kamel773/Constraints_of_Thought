from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.470339 units to create the base of the large cylinder.
result = cq.Workplane("XY").circle(0.2351695).extrude(0.75)

# Step 2: Extrude the sketched circle to a height of 0.75 units to create the large cylinder.
# This step is already included in the previous step.

# Step 3: Sketch a circle with a diameter of 0.152542 units, positioned 0.247881units from the edge of the large cylinder's base and 0.082627 units below its center, to create the base of the second cylinder.
second_cylinder = (cq.Workplane("XY")
                   .center(0, -0.247881)
                   .circle(0.076271)
                   .extrude(-0.082627))

# Step 4: Extrude the sketched circle for the second cylinder to a height of 0.082627units and then sketch a circle with a diameter of 0.075981 units, positioned concentrically with the second cylinder, to create the base of the third cylinder.
third_cylinder = (cq.Workplane("XY")
                   .center(0, -0.247881)
                   .circle(0.0379905)
                   .extrude(-0.190678))

# Combine the three cylinders into a single object.
combined = result.union(second_cylinder).union(third_cylinder)

# Rotate the entire assembly by -90 degrees around the Y-axis to orient it as desired.
final_result = combined.rotate((0,1, 0), angleDegrees=-90)

# Save the output as an STL file.
final_result.val().exportStl("MCTS.stl")