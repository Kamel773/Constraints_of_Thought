from cadquery import cq

# Create a new CadQuery assembly
plate = (cq.Workplane("XY").rect(0.231564, 0.028954).extrude(0.926255)
       # Sketch a smaller rectangle inside the original rectangle
     .faces("<Z").workplane().rect(0.057886, 0.0072385).cutThruAll()
      )
       # Position this smaller rectangle at the bottom of the original object
plate = plate.translate((0, 0, 0.005463))
       # Adjust the position of the entire part by translating it
plate = plate.translate((-0.050509, -0.014477, 0.286873))

# Export the plate as an STL file
plate.val().exportStl("CoT.stl")