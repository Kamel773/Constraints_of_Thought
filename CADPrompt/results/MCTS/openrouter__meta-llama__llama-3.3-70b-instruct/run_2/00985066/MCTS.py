from cadquery import cq

# Step 1: Sketch a block U-shaped object
U_shape = (cq.Sketch()
              .rect(0.35, 0.05, tag='column1')
              .translate((0.3, 0))
              .rect(0.3, 1.175, tag='horizontal')
              .translate((1.175, 0))
              .rect(0.35, 0.05, tag='column2'))

# Step 2: Extrude the U-shaped sketch to create the inverted table object
inverted_table = (cq.Workplane('XY').add(U_shape)
                           .extrude(0.725, tag='column1')
                           .faces('>Z').extrude(-0.725 + 0.025, tag='column2')
                           .faces('>Z').extrude(-0.025, tag='horizontal'))

# Step 3: Align and position the extruded object to ensure it is centered and oriented correctly
inverted_table = inverted_table.translate((0, 0, -0.725))

# Export the result as an STL file
inverted_table.val().exportStl('MCTS.stl')