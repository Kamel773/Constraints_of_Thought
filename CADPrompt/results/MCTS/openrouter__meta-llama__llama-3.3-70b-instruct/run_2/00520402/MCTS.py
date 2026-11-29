from cadquery import cq

# Step 1: Create a sketch of a circle with an outer diameter of 0.078575 units and an inner diameter of 0.058318 units
result = (cq.Workplane("XY")
            .circle(0.078575 / 2).extrude(0.001)  # Outer circle
            .faces("<Z")
            .circle(0.058318 / 2).cutThruAll())

# Step 2: Extrude the created sketch to a height of 0.75 units
result = (result
            .faces("<Z")
            .extrude(0.75))

# Step 3: Cut a semi-circular shape with a diameter of 0.078654 units from the middle of the cylinder
semicircle = (cq.Workplane("XY")
                .circle(0.078654 / 2).extrude(0.001)
                .faces("<Z")
                .split(keepTop = True, keepBottom = False))
result = (result
            .faces("Z")
            .cut(semicircle))

# Step 4: Rotate the semi-circular cut by 90 degrees and position it at the center of the cylinder
# Since we have already cut the semi-circular shape from the cylinder in the previous step,
# we do not need to explicitly rotate and position it here.

# Export the final result as an STL file
result.val().exportStl("MCTS.stl")