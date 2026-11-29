from cadquery import cq

# Create a new CadQuery assembly
result = cq

# Create a workplane at the origin
wp = cq.Workplane('XY')

# Create the rectangular prism
rect_prism = (wp
              .rect(1.5, 1.2)  # length, width
              .extrude(0.15)  # height
             )

# Create the large circular hole
large_hole = (wp
               .circle(0.3375)  # radius = diameter / 2
               .extrude(0.15)  # height
              )

# Create the smaller circular holes
small_hole_left = (wp
                   .moveTo(-0.75+ 0.033, 0)  # position on the left side
                   .circle(0.0984)  # radius = diameter / 2
                   .extrude(0.15)  # height
                  )

small_hole_right = (wp
                    .moveTo(0.75- 0.033, 0)  # position on the right side
                    .circle(0.0984)  # radius = diameter / 2
                    .extrude(0.15)  # height
                   )

# Subtract the holes from the prism
result = rect_prism.cut(large_hole).cut(small_hole_left).cut(small_hole_right)

# Export the result as an STL file
result.val().exportStl("CoT.stl")