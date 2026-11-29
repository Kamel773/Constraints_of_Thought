from cadquery import cq

cq = cq
# Create a new part
result = (cq.Workplane("XY")
           # Create a cylinder with a diameter of 1.5 units and a height of 0.440903 units
          .circle(0.75).extrude(0.440903)
           )
result.val().exportStl("ToT.stl")