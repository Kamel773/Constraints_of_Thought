from cadquery import cq

# Step 1: Sketch a circle with an outer diameter of 0.533654 units and an inner diameter of 0.499038 units to create the base of the hollow cylinder.
result = (cq.Workplane("XY")
           .circle(0.266827, forConstruction=False).circle(0.249519, forConstruction=False)
           .extrude(0.75)
           )

# Step 2: Extrude the sketched circle along the Z-axis to a height of 0.75 units to form the hollow cylinder.
# This step is already combined with step 1.

# Step 3: Create a circle at the bottom of the cylinder with an outer diameter of 0.533654 units to close it off.
result = (result
           .faces("<Z")
           .circle(0.266827).extrude(-0.01)
           )

# Create a tiny hollow circle in the middle of the bottom circle with a diameter of 0.090144 units and a depth of 0.034616 units.
result = (result
           .faces("<Z")
           .circle(0.045072).extrude(-0.034616)
           .faces("<Z")
           .circle(0.022536).extrude(-0.01)
           )

# Save the output as an STL file.
result.val().exportStl("MCTS.stl")