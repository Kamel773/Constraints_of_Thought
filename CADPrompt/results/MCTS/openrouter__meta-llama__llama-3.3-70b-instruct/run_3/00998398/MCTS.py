from cadquery import cq

top_height = 0.204477
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
extrude_length = 0.75

# Step 3: Position the sketched pentagon in the CAD workspace
pentagon = (cq.Workplane("XY")
              .moveTo(-mid_length/2 + mid_shift, 0)
              .lineTo(-bottom_length/2 + bottom_shift, -bottom_height)
              .lineTo(bottom_length/2 + bottom_shift, -bottom_height)
              .lineTo(mid_length/2 + mid_shift, 0)
              .lineTo(0, top_height)
              .close())

# Step 1: Sketch the irregular pentagon defined by the given points
pentagon_sketch = pentagon

# Step 2: Extrude the sketched pentagon by an amount almost two times the height of the pentagon
pentagonal_prism = pentagon_sketch.extrude(extrude_length)

# Step 4: Align the extruded prism with the global coordinate system
result = pentagonal_prism

result.val().exportStl("MCTS.stl")