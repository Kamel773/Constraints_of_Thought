from cadquery import cq

# Create a cylinder
result = (cq.Workplane("XY")
          .circle(0.375 / 2)
          .extrude(0.691189)
           )

# Define the cutting plane points
p1 = (0, -0.375 / 2, 0)
p2 = (0.208765, 0.375 / 2, 0.691189)
p3 = (-0.208765, -0.375 / 2, 0.691189)
p4 = (0, -0.375 / 2, 0)

# Create the cutting plane
cut_plane = (cq.Workplane("XY")
             .moveTo(p1[0], p1[1])
             .lineTo(p2[0], p2[1])
             .lineTo(p3[0], p3[1])
             .lineTo(p4[0], p4[1])
             .close()
             .extrude(-0.1, combine=False)
              )

# Cut the cylinder with the cutting plane
result = result.cut(cut_plane)

# Rotate and adjust the final object
result = result.rotate((0, 0, 0), (0, 0, 1), -45)
result = result.translate((0, 0, -0.691189 / 2))

# Save the result as STL
result.val().exportStl("CoT_RS.stl")