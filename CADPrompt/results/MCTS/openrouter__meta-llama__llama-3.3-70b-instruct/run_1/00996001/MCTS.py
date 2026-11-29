from cadquery import cq

# Create a U-shaped sketch
result = (cq.Workplane("XY")
           .rect(0.25, 0.083333)
           .faces("<Z")
           .fillet(0.01)
           .wires()
           .toPending()
           .add(cq.Workplane("XY")
                .moveTo(-0.083333, 0.083333)
                .rect(0.166667, 0.166667)
                .faces("<Z")
                .fillet(0.01)
                .wires())
           .toPending()
           .add(cq.Workplane("XY")
                .moveTo(0.25 - 0.083333, 0)
                .rect(0.166667, 0.166667)
                .faces("<Z")
                .fillet(0.01)
                .wires())
           .consolidate(True)
           )

# Extrude the U-shaped sketch to a height of 0.475 units
result = result.extrude(0.475)

# Create a small circular hole with a diameter of 0.1375 units at the center of the horizontal surface of the table
result = result.faces(">Z").hole(0.06875)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")