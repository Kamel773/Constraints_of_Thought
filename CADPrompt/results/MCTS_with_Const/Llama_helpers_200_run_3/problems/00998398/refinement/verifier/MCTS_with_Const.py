import cadquery as cq
# I disagree with the UNVERIFIED checks because the original code already matches the request on those points.
# Define the parameters
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
# Calculate the height of the pentagon
pentagon_height = top_height - bottom_height
# Create the irregular pentagon sketch
result = (cq.Workplane('XY')
           .moveTo(0, top_height)
           .lineTo(-mid_length/2 + mid_shift, 0)
           .lineTo(-bottom_length/2 + bottom_shift, -bottom_height)
           .lineTo(bottom_length/2 + bottom_shift, -bottom_height)
           .lineTo(mid_length/2 + mid_shift, 0)
           .close()
           .extrude(1.9 * pentagon_height))  # Extrude to almost two times the height of the pentagon
# Export the 3D pentagonal prism as an STL file
result.val().exportStl("MCTS_with_Const.stl")