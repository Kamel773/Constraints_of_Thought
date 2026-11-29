from cadquery import cq

d = 0.419231
h = 0.75
r = d / 2

# Create a sketch of two overlapping circles
result = (cq.Workplane('XY')
          .circle(r).circle(r).extrude(h)
          .translate((-.09259, -.022198, h/2))
          .union(cq.Workplane('XY')
                 .circle(r).circle(r).extrude(h)
                 .translate((0.082574, 0.01872, h/2)))
           )

# Save the output as an STL file
result.val().exportStl("ToT.stl")