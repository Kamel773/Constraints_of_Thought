from cadquery import cq

# Create a workplane and draw a rectangle
result = (cq.Workplane("XY")
           .rect(0.00875, 0.74801)
           .extrude(0.03125)
           # Create a cutout towards the bottom right side
           .faces("<Z")
           .workplane(-0.01875, 0.01875)
           .rect(0.1625, 0.0125)
           .cutThruAll()
          ).val().exportStl("CoT_RS.stl")