from cadquery import cq

# Step 1: Create a hollow cylinder
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness
hollow_cylinder = (cq.Workplane("XY").circle(outer_diameter / 2).extrude(width).faces("<Z").shell(wall_thickness))

# Step 2: Create a box-shaped solid for cutting
box_width = width
box_height = outer_diameter
box_depth = outer_diameter
box = (cq.Workplane("XY").rect(box_width, box_depth).extrude(box_height))

# Step 3: Cut out a sector of the hollow cylinder
open_pipe = hollow_cylinder.cut(box)

# Export the result as an STL file
open_pipe.val().exportStl("MCTS.stl")