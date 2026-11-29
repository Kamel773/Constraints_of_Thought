from cadquery import cq

# Step 1: Sketch a circle with an outer diameter of 0.533654 units and an inner diameter of 0.499038 units to define the hollow cylinder's base shape.
result = (cq.Workplane("XY")
           .circle(0.266827).circle(0.249519).extrude(0.75)
           )

# Step 2: Extrude the sketched circle along the Z-axis to a height of 0.75 units to form the hollow cylinder.
# This step is already included in the previous step.

# Step 3: Create a circle at the bottom of the cylinder with an outer diameter equal to the outer diameter of the cylinder's base to close it off.
result = (result.faces("<Z").workplane()
           .circle(0.266827).extrude(-0.01)
           )

# Create a tiny hollow circle in the middle of the bottom circle with a diameter of 0.090144 units and a depth of 0.034616 units.
result = (result.faces("<Z").workplane()
           .circle(0.045072).extrude(-0.034616)
           )

# Save the output as an STL file.
result.val().exportStl("MCTS.stl")