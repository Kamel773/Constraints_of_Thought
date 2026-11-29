from cadquery import cq

# Step 1: Create a square base with specified dimensions
square_base = cq.Workplane("XY").rect(0.990099, 0.415842)

# Step 2: Extrude the square base to form the square block
square_block = square_base.extrude(0.99099)

# Step 3: Sketch a circle on the top surface for the hole
hole_circle = square_block.faces("+Z").workplane().circle(0.471867/ 2)

# Step 4: Perform a negative extrusion to create the circular hole
block_with_hole = square_block.cut(hole_circle.extrude(-0.990099, combine=False))

# Step 5: Sketch an annulus on the top surface for the pipe
pipe_annulus = square_block.faces("+Z").workplane().circle(0.517113 / 2).cut(cq.Workplane("XY").circle(0.471867 / 2).extrude(0.001))

# Step 6: Extrude the annulus to form the hollow pipe
hollow_pipe = pipe_annulus.extrude(0.334158)

# Step 7: Combine the block with hole and the hollow pipe, then adjust the assembly's position
assembly = block_with_hole.union(hollow_pipe).translate((0,0.207921, 0.025308))

# Export the assembly as an STL file
assembly.val().exportStl("Const.stl")