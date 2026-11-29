from cadquery import cq

# Create a sketch of a circle with an outer diameter of 0.078575 units and an inner diameter of 0.058318 units
result = (cq.Workplane("XY")
        .circle(0.078575 / 2).circle(0.058318 / 2).extrude(0.75)
           # Cut a semi-circular shape with a diameter of 0.078654 units from the middle of the cylinder
        .faces("<Z").workplane().center(0, 0).circle(0.078654 / 2).cutThruAll()
           )

# Save the output as an STL file
result.val().exportStl("MCTS.stl")