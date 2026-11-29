from cadquery import cq
import numpy as np

# Step 1: Create a main rectangular sketch
main_rect = cq.Workplane("XY").rect(0.636792, 0.56638).extrude(0.099057)

# Step 2: Add two smaller rectangular sketches symmetrically on either side of the main rectangle
small_length = 0.636792 + 0.113207*2
small_width = 0.141509
small_rect1 = (cq.Workplane("XY").rect(small_width, small_length).translate(vec=(-small_length/2 - 0.636792/2, 0, 0))).extrude(0.099057)
small_rect2 = (cq.Workplane("XY").rect(small_width, small_length).translate(vec=(small_length/2 + 0.636792/2, 0, 0))).extrude(0.099057)

# Step 3: Combine the main and smaller rectangular sketches into a single shape
combined_shape = main_rect.union(small_rect1).union(small_rect2)

# Step 4: Create a circular hole sketch at the center of the extruded object
hole_diameter = 0.318396
hole_radius = hole_diameter/2
hole = cq.Workplane("XY").circle(hole_radius).extrude(0.099057)

# Step 5: Cut the circular hole through the center of the extruded object
final_shape = combined_shape.cut(hole)

# Export the final shape as an STL file
final_shape.val().exportStl("Const.stl")