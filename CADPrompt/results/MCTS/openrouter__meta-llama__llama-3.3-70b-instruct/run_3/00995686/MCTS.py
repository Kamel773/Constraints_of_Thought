from cadquery import cq

# Step 1: Create a hollow cylinder
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness
result = (cq.Workplane("XY").circle(outer_diameter/2).extrude(width)
           - cq.Workplane("XY").circle(inner_diameter/2).extrude(width))

# Step 2 & 3: Cut out a sector of the hollow cylinder by removing a box-shaped section
box_width = width
box_height = outer_diameter
box_depth = outer_diameter
cut_out = (cq.Workplane("XY")
             .rect(box_width, box_depth)
             .extrude(box_height)
             .translate((0, -box_depth/2 + inner_diameter/2, 0)))
result = result.cut(cut_out)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")