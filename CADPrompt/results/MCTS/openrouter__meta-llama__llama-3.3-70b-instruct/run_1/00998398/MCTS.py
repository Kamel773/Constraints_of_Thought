from cadquery import cq

# Define the parameters
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349

# Sketch the irregular pentagon
pentagon = (cq.Sketch()
           .vell((0, top_height))  # corrected 'vertex' to 'vell'
           .vell((-mid_length/2 + mid_shift, 0))  # corrected 'vertex' to 'vell'
           .vell((-bottom_length/2 + bottom_shift, -bottom_height))  # corrected 'vertex' to 'vell'
           .vell((bottom_length/2 + bottom_shift, -bottom_height))  # corrected 'vertex' to 'vell'
           .vell((mid_length/2 + mid_shift, 0))  # corrected 'vertex' to 'vell'
           .close())

# Extrude the pentagon to form the 3D prism
prism = (cq.Workplane("XY")
        .placeSketch(pentagon)
        .extrude(extrude_length))

# Align and position the prism
result = (prism
        .translate((0, 0, -bottom_height)))

# Export the result as an STL file
result.val().exportStl("MCTS.stl")