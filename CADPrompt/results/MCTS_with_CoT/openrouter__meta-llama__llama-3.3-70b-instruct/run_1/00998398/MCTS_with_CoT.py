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
pentagon = (cq.Workplane("XY")
            .moveTo(-mid_length/2 + mid_shift, 0)
            .lineTo(-bottom_length/2 + bottom_shift, -bottom_height)
            .lineTo(bottom_length/2 + bottom_shift, -bottom_height)
            .lineTo(mid_length/2 + mid_shift, 0)
            .lineTo(0, top_height)
            .close()
             )

# Extrude the irregular pentagon sketch to form the 3D pentagonal prism
prism = pentagon.extrude(extrude_length)

# Refine the 3D pentagonal prism by adding fillets to the sharp edges and corners
result = prism.fillet(0.01)

# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")