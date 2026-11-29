from cadquery import cq

cq = cq
# Create a new CAD query
result = (cq.Workplane("XY")
           # Create a large cylinder
           .circle(0.75).extrude(0.375)
           # Create a central hole
           .faces("<Z").workplane().circle(0.09375).cutThruAll()
           # Create three smaller holes in a triangular formation
           .faces("<Z").workplane().move(0.24375, 0).circle(0.05625).cutThruAll()
           .faces("<Z").workplane().move(-0.121875, 0.211812).circle(0.05625).cutThruAll()
           .faces("<Z").workplane().move(-0.121875, -0.211812).circle(0.05625).cutThruAll())

# Save the output as an STL file
result.val().exportStl("ToT.stl")