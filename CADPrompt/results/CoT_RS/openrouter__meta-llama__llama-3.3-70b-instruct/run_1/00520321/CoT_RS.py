from cadquery import cq

# Create a rectangular prism
lego_block = (cq.Workplane("XY")
                  .rect(1.23418, 0.617188)
                  .extrude(0.75)
                  )

# Create two short cylinders
cylinder1 = (cq.Workplane("XY")
               .moveTo((1.23418 / 2) - (0.380469 / 2) - 0.118359, 0)
               .circle(0.380469 / 2)
               .extrude(-0.140625)
               )

cylinder2 = (cq.Workplane("XY")
               .moveTo((1.23418 / 2) + (0.380469 / 2) + 0.118359, 0)
               .circle(0.380469 / 2)
               .extrude(-0.140625)
               )

# Combine the rectangular prism and cylinders
lego_block = lego_block.union(cylinder1)
lego_block = lego_block.union(cylinder2)

# Save the output as an STL file
result = lego_block.val().exportStl("CoT_RS.stl")