from cadquery import cq

# Step 1: Sketch a cylinder with a diameter of 0.651607 units and a width of 0.325804 units to form the base of the whistle.
result = (cq.Workplane("XY")
            .circle(0.651607 / 2).extrude(0.325804)
             )

# Step 2: Extrude a rectangular block from the top, center of one sector of the cylinder's curved surface, with dimensions 0.201998 units width, 0.065161 units height, and 0.839006 units length, and position it to be centered and slightly raised relative to the top surface of the cylinder.
result = (result
            .faces(">Z")
            .workplane(centerOption="CenterOfMass")
            .rect(0.201998, 0.839006).extrude(0.065161)
             )

# Step 3: Cut a small, circular hole through the center of the rectangular block to create the whistle's sound-producing aperture.
result = (result
            .faces(">Z")
            .workplane(centerOption="CenterOfMass")
            .circle(0.05).cutThruAll()
             )

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")