from cadquery import cq

# Step 1: Create a hollow cylinder
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness

result = (cq.Workplane("XY")
           .circle(outer_diameter / 2)
           .extrude(width)
           .faces("<Z")
           .circle(inner_diameter / 2)
           .extrude(width)
           .combine()
           )

# Step 3: Position the box-shaped section to intersect with the hollow cylinder
box_width = width
box_height = outer_diameter
box_depth = outer_diameter
box = (cq.Workplane("XY")
       .rect(box_width, box_depth)
       .extrude(box_height)
       )

# Step 2: Cut out a sector of the hollow cylinder by subtracting the box-shaped section
result = result.cut(box)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")