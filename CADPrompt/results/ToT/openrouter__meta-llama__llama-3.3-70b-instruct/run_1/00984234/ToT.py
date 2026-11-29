from cadquery import cq

# Create a sketch of a rectangle
result = (cq.Workplane("XY")
          .rect(0.982759, 0.124138)
          .extrude(0.827586)
          .faces("<Z")
          .rect(0.444828, 0.124138)
          .cutThruAll()
          .translate((0.982759-0.444828-0.444828,0))
          .rect(0.444828, 0.124138)
          .cutThruAll()
          .translate((0, 0.124138/2, 0.827586/2 + 0.077586/2))
          )

result.val().exportStl("ToT.stl")