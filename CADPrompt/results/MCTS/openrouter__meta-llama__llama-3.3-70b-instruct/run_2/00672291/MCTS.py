from cadquery import cq

# Create a new CadQuery assembly is not needed in this case

# Step 1: Sketch the L shape on the X-Y plane
L_shape = (cq.Sketch()
            .rect(0.75, 0.3)
            .translate((0, 0.3))
            .rect(0.15, 0.015))

# Step 2: Extrude the L-shaped sketch to a thickness of 0.015 units
L_backet = L_shape.val().extrude(0.015)

# Step 3: Position the top extension of the L-bracket to be flush with the top edge of the main body
L_backet = L_backet.translate((0, 0, 0))

# Save the output with.val().exportStl("MCTS.stl")
L_backet.val().exportStl("MCTS.stl")