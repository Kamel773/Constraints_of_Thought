from cadquery import cq

# Create a sketch of a circle with an outer diameter of 1.5 units and an inner diameter of 1.473934 units
ring = (cq.Workplane("XY").circle(0.75).extrude(0.26068)
               .faces("+Z").workplane().circle(0.736967).cutThruAll())

# Export the result to an STL file
ring.val().exportStl("MCTS.stl")