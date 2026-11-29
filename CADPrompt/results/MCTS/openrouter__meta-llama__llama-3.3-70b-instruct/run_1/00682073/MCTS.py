from cadquery import cq

# Create a rectangular sketch with dimensions 0.75 units in length and 0.5 units in width.
result = (cq.Workplane("XY")
           .rect(0.75, 0.5)
           .extrude(0.75)
           # Sketch another rectangle with dimensions 0.25 units in length and 0.5 units in height
           # and position it in the middle of the first rectangle, aligned with the top edge.
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .rect(0.25, 0.5)
           # Negatively extrude the smaller rectangular sketch by 0.25 units to create a cutout
           # in the original block and form the U shape.
           .cutThruAll()
           )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")