from cadquery import cq

# Create a rectangular prism
lego_block = (cq.Workplane("XY")
                  .rect(1.23418, 0.617188)
                  .extrude(0.75)
                  )

# Create two short cylinders
cylinder1 = (cq.Workplane("XY")
              .circle(0.1902345)
              .extrude(0.140625)
              .translate([(1.23418 - 0.380469 - 0.118359 - 0.118359) / 2, 0, 0])
              )

cylinder2 = (cq.Workplane("XY")
              .circle(0.1902345)
              .extrude(0.140625)
              .translate([(0.380469 + 0.118359 + 0.118359 - 1.23418) / 2, 0, 0])
              )

# Combine the rectangular prism and the cylinders
result = lego_block.union(cylinder1).union(cylinder2)

# Save the result as an STL file
result.val().exportStl("CoT.stl")