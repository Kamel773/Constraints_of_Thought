from cadquery import cq

# Step 1: Create a square base with specified dimensions.
length = 0.990099
width = 0.415842
square_base = cq.Workplane("XY").rect(length, width)

# Step 2: Extrude the square base to form the square block.
height = 0.990099
square_block = square_base.extrude(height)

# Step 3: Sketch a circle on the top surface for the hole.
diameter = 0.471867
radius = diameter / 2
circle = square_block.faces("+Z").workplane().circle(radius)

# Step 4: Perform a negative extrusion to create the circular hole.
hole_depth = height
circular_hole = circle.cutBlind(-hole_depth)

# Step 5: Sketch an annulus on the top surface for the hollow pipe.
inner_diameter = 0.471867
outer_diameter = 0.517113
inner_radius = inner_diameter / 2
outer_radius = outer_diameter / 2
annulus = square_block.faces("+Z").workplane().circle(outer_radius).circle(inner_radius)

# Step 6: Extrude the annulus upwards to form the hollow pipe.
pipe_height = 0.334158
hollow_pipe = annulus.extrude(pipe_height)

# Step 7: Combine the square block and the hollow pipe, and subtract the circular hole.
assembly = square_block.union(hollow_pipe).cut(circular_hole)

# Step 8: Translate the entire assembly to the specified position.
translation_x = 0
translation_y = -0.207921
translation_z = 0.025308
final_assembly = assembly.translate((translation_x, translation_y, translation_z))

# Export the final assembly as an STL file.
final_assembly.val().exportStl("Const.stl")