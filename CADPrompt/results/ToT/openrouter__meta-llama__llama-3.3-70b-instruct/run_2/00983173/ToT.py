from cadquery import cq

cq = cq
# Create a square with dimensions 1.3125 inches by 1.3125 inches and extrude it to a height of 0.0625 inches
result = (cq.Workplane("XY")
          .rect(1.3125, 1.3125)
          .extrude(0.0625)
           # Create four tiny circular holes, each with a diameter of 0.05 inches
          .faces("<Z")
          .hole(0.025, 0.0625)
          .translate((0.65625, 0.65625, 0))
          .hole(0.025, 0.0625)
          .translate((-1.3125, 0, 0))
          .hole(0.025, 0.0625)
          .translate((0, -1.3125, 0))
          .hole(0.025, 0.0625)
           # Create a hollow cylinder with an outer diameter of 1 inch and an inner diameter of 0.9375 inches
          .workplane(offset=0.0625)
          .circle(0.5).extrude(0.6875)
          .workplane(offset=0.0625)
          .circle(0.46875).extrude(0.6875)
           # Position this cylinder so that it intersects the square in the middle and extends through it
          .cut(cq.Workplane("XY", (0, 0, 0.0625))
                .circle(0.5).extrude(0.6875)
                .workplane(offset=0.0625)
                .circle(0.46875).extrude(0.6875))
           # The entire assembly should be translated slightly in the Z-axis by approximately 0.03125 inches
          .translate((0, 0, 0.03125)))
result.val().exportStl("ToT.stl")