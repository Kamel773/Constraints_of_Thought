from cadquery import cq

# Step 1: Sketch a right triangle with a base of 0.20312 units and a height of 0.20312 units in the X-Y plane.
result = (cq.Workplane("XY")
            .moveTo(0, 0)
            .lineTo(0.20312, 0)
            .lineTo(0, 0.20312)
            .close()
             # Step 2: Extrude the sketched right triangle to a height of 0.75 units in the Z-direction.
            .extrude(0.75)
             # Step 3: Rotate the resulting 3D object by -90 degrees around the Y-axis.
            .rotateAboutCenter(cq.Vector(0,1,0), -90)
            )

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")