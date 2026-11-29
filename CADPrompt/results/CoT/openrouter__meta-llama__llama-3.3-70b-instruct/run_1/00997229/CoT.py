from cadquery import cq

# Create a sketch of a long rectangle with circles at the ends
rect = cq.Workplane('XY').rect(0.848067, 0.197368)

# Replace the ends of the rectangle with two circles
sketch = (cq.Workplane('XY')
            .circle(0.157782/2).extrude(0.001) # smaller circle
            .translate((0.848067/2 -0.157782/2, 0))
            .add(cq.Workplane('XY')
                 .circle(0.196626/2).extrude(0.001) # larger circle
                 .translate((-0.848067/2 + 0.196626/2, 0)))
            .add(rect)
           )

# Extrude the sketch to form the basic shape of the wrench
wrench = sketch.extrude(0.1) # adjust the height as needed

# Create two circular holes within the two circular ends of the wrench
hole1 = (cq.Workplane('XY')
          .circle(0.094737/2).extrude(0.1, taper=0) # smaller hole
         )
hole2 = (cq.Workplane('XY')
          .circle(0.094737/2).extrude(0.1, taper=0) # larger hole
         )

# Cut the holes from the wrench
result = (wrench
          .faces('>Z').workplane(-0.05).cut(hole1.translate((0.848067/2 - 0.157782/2, 0)))
          .faces('<Z').workplane(0.05).cut(hole2.translate((-0.848067/2 + 0.196626/2, 0)))
         )

# Save the result as an STL file
result.val().exportStl('CoT.stl')