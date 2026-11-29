from cadquery import cq

cq = cq
# Create a sketch of a circle with a diameter of 0.567213 units
result = (cq.Workplane("XY").circle(0.283607).extrude(0.5625)
       # Draw another circle centered at the same point with half the diameter of the original circle
       .faces(">Z").workplane().circle(0.133011).extrude(0.1875))

# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")