from cadquery import cq

cq = cq
# Create a new CAD query object
result = (cq.Workplane("XY")
           # Create a large cylinder
           .circle(0.75).extrude(0.375)
           # Create a central hole through the cylinder
           .faces("<Z")
           .hole(0.09375)
           # Add three smaller holes in a triangular formation
           .faces("<Z")
           .hole(0.05625)
           # Position the first hole
           .workplane(offset=0.24375, centerOption="CenterOfMass")
           .moveTo(0.2125, 0).hole(0.05625)
           # Position the second hole
           .workplane(offset=0.24375, centerOption="CenterOfMass")
           .moveTo(-0.10625, 0.1845).hole(0.05625)
           # Position the third hole
           .workplane(offset=0.24375, centerOption="CenterOfMass")
           .moveTo(-0.10625, -0.1845).hole(0.05625))

# Export the result to an STL file
result.val().exportStl("ToT.stl")