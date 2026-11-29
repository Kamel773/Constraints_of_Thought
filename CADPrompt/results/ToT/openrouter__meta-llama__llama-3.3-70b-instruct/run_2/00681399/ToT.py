from cadquery import cq

def create_hollow_pipe():
    # Create the square block
    block = (cq.Workplane("XY")
              .rect(0.990099, 0.415842)
              .extrude(0.990099)
             )
    # Create the circular hole
    hole = (cq.Workplane("XY", (0, 0, 0.990099))
             .circle(0.471867 / 2)
             .extrude(-0.990099, combine=False)
            )
    # Create the annulus for the hollow pipe
    pipe = (cq.Workplane("XY", (0, 0, 0.990099))
             .circle(0.517113 / 2)
             .circle(0.471867 / 2)
             .extrude(0.334158)
            )
    # Combine the block, hole, and pipe
    assembly = block.cut(hole).union(pipe)
    # Translate the assembly
    assembly = assembly.translate((0, -0.207921, 0.025308))
    return assembly

# Export the assembly as an STL file
result = create_hollow_pipe()
result.val().exportStl("ToT.stl")