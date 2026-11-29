import cadquery as cq
# Define the parameters
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
bottom_height = 0.279461
top_height = 0.204477
mid_shift = 0.004644
bottom_shift = 0.002349
# Create a sketch of the irregular pentagon
top_vertex = (0, top_height)
middle_left_vertex = (-mid_length/2 + mid_shift, 0)
bottom_left_vertex = (-bottom_length/2 + bottom_shift, -bottom_height)
bottom_right_vertex = (bottom_length/2 + bottom_shift, -bottom_height)
middle_right_vertex = (mid_length/2 + mid_shift, 0)
# Define the workplane and create the pentagon sketch
result = (cq.Workplane('XY')
          .moveTo(*top_vertex)
          .lineTo(*middle_left_vertex)
          .lineTo(*bottom_left_vertex)
          .lineTo(*bottom_right_vertex)
          .lineTo(*middle_right_vertex)
          .close()
           # Extrude the pentagon sketch to form the 3D pentagonal prism
          .extrude(extrude_length))
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")