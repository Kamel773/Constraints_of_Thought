from cadquery import cq

# Create a sketch of two concentric circles representing the outer and inner diameters of the ring.
ring = (cq.Workplane("XY")
           .circle(1.5 / 2).circle(1.45232 / 2)
           .extrude(0.01463)
           )

# Use the resulting solid to create the final ring by subtracting the inner cylinder from the outer cylinder.
ring = ring.faces("<Z").fillet(0.001)
result = ring.val().exportStl("MCTS.stl")