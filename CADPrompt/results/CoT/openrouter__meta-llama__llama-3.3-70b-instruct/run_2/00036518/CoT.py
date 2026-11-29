from cadquery import cq

# Create a cylinder
result = (cq.Workplane("XY")
          .circle(0.375 / 2)
          .extrude(0.691189)
           )

# Define the points for the cutting plane
p1 = (0, -0.375/2, 0)
p2 = (-0.208765/2, 0.375/2, 0.691189)
p3 = (0.208765/2, 0.375/2, 0.691189)
p4 = (0, 0.375/2, 0)

# Create the cutting plane
cut = (cq.Workplane("XY")
      .moveTo(p1[0], p1[1])
      .lineTo(p2[0], p2[1])
      .lineTo(p3[0], p3[1])
      .lineTo(p4[0], p4[1])
      .close()
      .extrude(0.1)
       )

# Slice the cylinder
result = result.cut(cut)

# Rotate and adjust the final object
result = result.rotate((0,0,0), (0,0,1), 0)
result = result.translate((0,0,0))

# Export the result as an STL file
result.val().exportStl("CoT.stl")