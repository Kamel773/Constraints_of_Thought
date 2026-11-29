from cadquery import cq

# Step 1: Sketch the L-shaped profile
L_bracket = (cq.Sketch()
            .segment((0, 0), (0.75, 0))  # Main body length
            .segment((0.75, 0), (0.75, 0.015))  # Main body width
            .segment((0.75, 0.015), (0.75 - 0.15, 0.015))  # Top extension width
            .segment((0.75 - 0.15, 0.015), (0.75 - 0.15, 0))  # Connection to main body
            .close()  # Close the sketch
             )

# Step 2 & 3: Extrude the L-shaped sketch and position the top extension
L_bracket = (cq.Workplane("XY")
            .add(L_bracket)
            .extrude(0.3)  # Extrude to the height of the main body
             )

# Step 4: No need for cutting, as we've already defined the exact shape in the sketch

# Export the result as an STL file
L_bracket.val().exportStl("MCTS.stl")