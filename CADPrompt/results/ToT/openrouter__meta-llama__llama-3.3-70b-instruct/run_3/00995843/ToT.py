from cadquery import cq

cq = cq
# Create a sketch of a circle with a diameter of 0.567213 units
result = (cq.Workplane("XY")
           .circle(0.283607 / 2).extrude(0.5625)
           # Draw another circle centered at the same point with half the diameter of the original circle
           .faces(">Z")
           .circle(0.283607 / 4).extrude(0.1875)
           )
# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")