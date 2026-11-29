from cadquery import cq

# Step 1: Sketch a circle with a diameter of 1.5 units to create the base of the larger cylinder.
result = (cq.Workplane("XY")
           .circle(0.75).extrude(0.114796)
           # Step 3: Sketch a circle with a diameter of 1.17857 units to create the base of the smaller cylinder.
           # Step 2 (reordered after step 3 for logical coherence): Extrude the sketched circle to a height of 0.306123 units to create the smaller top cylinder.
           #       and position it on top of the larger cylinder by translating it vertically by the height of the base cylinder.
           .faces("<Z").fillet(0.01)
           .workplane(offset=0.114796, invert=True).circle(0.589285).extrude(0.306123)
           )

# Save the output as an STL file named "MCTS.stl"
result.val().exportStl("MCTS.stl")