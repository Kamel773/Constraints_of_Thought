from cadquery import cq

cq = cq

# Create a sketch of two concentric circles
ring = (cq.Workplane("XY")
           .circle(1.5 / 2).circle((1.5 - 0.013033 - 0.013033) / 2)
           .extrude(0.26068))

# Align the extruded cylindrical ring with the global y-axis
ring = ring.faces("<Y").fillet(0.01)

# Position the cylindrical ring at the desired coordinates in the CAD environment
ring = ring.translate((0, 0, 0))

# Save the output with .val().exportStl("MCTS.stl")
ring.val().exportStl("MCTS.stl")