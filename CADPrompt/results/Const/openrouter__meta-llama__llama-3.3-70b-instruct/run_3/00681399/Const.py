from cadquery import cq

# Create a square base with specified dimensions
square_base = cq.Workplane("XY").rect(0.990099, 0.415842)

# Extrude the square base to form the square block
square_block = square_base.extrude(0.990099)

# Sketch a circle on the top surface for the hole
hole_circle = cq.Workplane("XY").circle(0.471867 / 2).extrude(-0.990099)

# Perform a negative extrusion to create the circular hole
square_block_with_hole = square_block.cut(hole_circle)

# Sketch an annulus on the top surface for the hollow pipe
annulus = (cq.Workplane("XY")
              .circle(0.517113 / 2)
              .extrude(0.334158)
              .cut(cq.Workplane("XY").circle(0.471867 / 2).extrude(0.334158)))

# Extrude the annulus upwards to form the hollow pipe
hollow_pipe = annulus

# Combine the square block with the hollow pipe
assembly = square_block_with_hole.union(hollow_pipe)

# Translate the entire assembly to the specified position
final_assembly = assembly.translate((0, -0.207921, 0.025308))

# Export the final assembly as an STL file
final_assembly.val().exportStl("Const.stl")