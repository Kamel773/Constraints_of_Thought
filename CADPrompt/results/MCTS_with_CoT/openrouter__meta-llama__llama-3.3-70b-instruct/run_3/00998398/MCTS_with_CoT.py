import cadquery as cq
# Define the parameters
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
# Create a sketch of the irregular pentagon
tp1 = (0, top_height)
tp2 = (-mid_length/2 + mid_shift, 0)
tp3 = (-bottom_length/2 + bottom_shift, -bottom_height)
tp4 = (bottom_length/2 + bottom_shift, -bottom_height)
tp5 = (mid_length/2 + mid_shift, 0)
# Create the pentagon sketch
pentagon = (cq.Workplane('XY').moveTo(*tp1).lineTo(*tp2).lineTo(*tp3).lineTo(*tp4).lineTo(*tp5).lineTo(*tp1).close())
# Extrude the pentagon sketch to form the 3D pentagonal prism
prism = pentagon.extrude(extrude_length)
# Refine and dimension the prism according to the given parameters
result = prism
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")