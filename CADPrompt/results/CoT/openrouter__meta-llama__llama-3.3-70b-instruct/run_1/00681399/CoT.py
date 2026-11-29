from cadquery import cq

# Create a square block
block = (cq.Workplane("XY")
           .rect(0.990099, 0.415842)
           .extrude(0.990099)
           )

# Create a circular hole on the top surface of the block
hole = (cq.Workplane("XY", (0, 0, 0.990099))
         .circle(0.471867/2)
         .extrude(-0.990099)
         )

# Create an annulus on the top surface of the block
annulus = (cq.Workplane("XY", (0, 0, 0.990099))
            .circle(0.517113/2)
            .circle(0.471867/2)
            .extrude(0.334158)
            )

# Combine the block, hole, and annulus to form the hollow pipe
assembly = block.cut(hole).union(annulus)

# Translate the assembly to the desired position
result = assembly.translate((0, -0.207921, 0.025308))

# Save the result as an STL file
result.val().exportStl("CoT.stl")