from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect_length = 0.47368
rect_width = 0.31579
rect_height = 0.75
rect_base = cq.Workplane("XY").rect(rect_length, rect_width).extrude(rect_height)

# Step 2: Position a cylinder above the midpoint of the rectangle.
cylinder_diameter = 0.196206
cylinder_radius = cylinder_diameter / 2
cylinder_top_distance_from_rectangle_top = 0.146132
cylinder = (cq.Workplane("XY")
              .circle(cylinder_radius)
              .extrude(rect_height + cylinder_top_distance_from_rectangle_top))

# Step 3: Negatively extrude the cylinder through the block to create a circular hole.
cylinder_extrusion_depth = rect_height + cylinder_top_distance_from_rectangle_top
rect_base_with_circular_hole = rect_base.cut(cylinder)

# Step 4: Create a thin slit with specified width extending from the top of the circular hole to the shorter edge of the rectangle.
slit_width = 0.007895
slit_height = 0.196132
slit = (cq.Workplane("XY")
         .rect(slit_width, slit_height)
         .extrude(rect_width))

# Position the slit
slit = slit.translate((rect_length / 2 - slit_width / 2, -rect_width / 2 + slit_height / 2, rect_height - cylinder_top_distance_from_rectangle_top - slit_height))

# Step 5: Combine all features to form the final object.
final_object = rect_base_with_circular_hole.cut(slit)

# Save the final object as an STL file
final_object.val().exportStl("Const.stl")