from cadquery import cq

top_height = 0.204477
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
extrude_length = 0.75

# Step 1: Sketch the irregular pentagon defined by the given points in the X-Y plane.
result = (cq.Workplane("XY")
           .moveTo(0, top_height)
           .lineTo(-mid_length/2 + mid_shift, 0)
           .lineTo(-bottom_length/2 + bottom_shift, -bottom_height)
           .lineTo(bottom_length/2 + bottom_shift, -bottom_height)
           .lineTo(mid_length/2 + mid_shift, 0)
           .close()
           )

# Step 2: Extrude the sketched irregular pentagon by an amount almost two times the height of the pentagon, specifically by 0.75 units, to form the 3D pentagonal prism.
result = result.extrude(extrude_length)

# Step 3: Position the 3D pentagonal prism in the desired orientation and location within the CAD environment.
# No specific positioning is required in this case, so we proceed to export the result.
result.val().exportStl("MCTS.stl")