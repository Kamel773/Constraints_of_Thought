from cadquery import cq

# Step 1: Create a sketch of a circle with an outer diameter of 0.533654 units and an inner diameter of 0.499038 units
outer_diameter = 0.533654
inner_diameter = 0.499038
height = 0.75
tiny_diameter = 0.090144
tiny_depth = 0.034616

cylinder = (cq.Workplane("XY")
             .circle(outer_diameter/2).circle(inner_diameter/2).extrude(height))

# Step 2: Extrude the sketch of the hollow cylinder's cross-section along the Z-axis to a height of 0.75 units
# This is already done in step 1

# Step 3: Create a sketch of a circle with a diameter of 0.090144 units at the center of the bottom face of the cylinder
# and extrude it downwards by 0.034616 units to form the tiny hollow circle
tiny_hole = (cq.Workplane("XY")
               .circle(tiny_diameter/2).extrude(-tiny_depth))

# Step 4: Close the bottom of the cylinder by extruding a circle with a diameter of 0.533654 units,
# and then unite the tiny hollow circle with the large cylinder to finalize the model
closed_cylinder = (cylinder
                   .faces("<Z")
                   .circle(outer_diameter/2)
                   .extrude(-0.001)  # Close the bottom
                   .union(tiny_hole)
                   .union(cylinder))

closed_cylinder.val().exportStl("MCTS.stl")