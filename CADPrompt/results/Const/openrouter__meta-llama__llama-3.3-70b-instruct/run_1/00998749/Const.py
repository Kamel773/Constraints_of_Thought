from cadquery import cq

# Define the dimensions
width = 0.440093
height = 0.143395
depth = 0.143395
outer_width = 0.440093
outer_height = 0.143395
inner_width = 0.382387
inner_height = 0.721321
chamfer_radius = 0.017381
wall_height = 0.131228
translation_x = (outer_width / 2) - 0.030417
translation_y = (outer_height / 2) - 0.030417 + 0.001564
translation_z = (depth / 2)

# Step 1: Sketch a rectangle for the base of the box
base = cq.Workplane('XY').rect(width, height).extrude(depth)

# Step 2: Extrude the rectangle to form the base of the box
base = base.faces('>Z').fillet(chamfer_radius)

# Step 3: Sketch the outer walls of the box on the top surface of the base
outer_walls = cq.Workplane('XY').rect(outer_width, outer_height).extrude(wall_height)

# Step 4: Sketch the inner walls of the box on the top surface of the base
inner_walls = cq.Workplane('XY').rect(inner_width, inner_height).extrude(wall_height).faces('+Z').fillet(chamfer_radius)

# Step 5: Add a small rounded edge or chamfer to the inside corners of the wall
walls = outer_walls.cut(inner_walls)

# Step 6: The walls are already extruded in step 3

# Step 7: Translate the box to the center with the given coordinates
box = base.union(walls).translate((translation_x, translation_y, translation_z))

# Save the output as STL
box.val().exportStl('Const.stl')