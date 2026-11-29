from cadquery import cq

cq = cq
# Create a large cylinder
result = (cq.Workplane("XY")
           .circle(0.75)
           .extrude(0.375)
           # Create a central hole
           .faces("<Z")
           .hole(0.09375)
           # Add three smaller holes in a triangular formation
           .faces("<Z")
           .hole(0.05625)
           .translate((0.2125, 0, 0))
           .hole(0.05625)
           .translate((-0.2125, 0.3695, 0))
           .hole(0.05625)
           )

result.val().exportStl("ToT.stl")