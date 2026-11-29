from cadquery import cq

cq = cq
# Create a new CADQuery assembly
pipe = (cq.Workplane("XY")
       # Create the inner circle
      .circle(0.35124).extrude(0.75)
       # Create the outer circle for the flange
      .faces("<Z")
      .circle(0.4125).extrude(-0.01125))

# Save the output as an STL file
pipe.val().exportStl("ToT.stl")