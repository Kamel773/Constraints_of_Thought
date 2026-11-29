from cadquery import Workplane, Assembly, Color

# Step 1: Create a rectangular base plate with specified dimensions
rect_length = 0.47368
rect_width = 0.31579
rect_height = 0.75
rect = Workplane("XY").rect(rect_length, rect_width).extrude(rect_height)

# Step 2: Position a cylinder above the midpoint of the rectangle
import math
import cadquery as cq

cylinder_diameter = 0.196206
cylinder_radius = cylinder_diameter / 2
cylinder_top_distance_from_rect_top = 0.146132
cylinder = (Workplane("XY")
             .circle(cylinder_radius)
             .extrude(rect_height + cylinder_top_distance_from_rect_top)
             .translate((0, 0, cylinder_top_distance_from_rect_top)))

# Step 3: Negatively extrude the cylinder through the block to create a circular hole
hole_diameter = 0.196206
hole_radius = hole_diameter / 2
hole_depth = rect_height
hole = (Workplane("XY")
        .circle(hole_radius)
        .extrude(hole_depth)
        .translate((0, 0, -cylinder_top_distance_from_rect_top)))

# Step 4: Create a thin slit with specified width extending from the top of the circular hole
slit_width = 0.007895
slit_height = 0.553868
slit = (Workplane("XY")
        .rect(slit_width, slit_height)
        .extrude(cylinder_diameter)
        .translate((rect_length / 2 - slit_width / 2, 0, rect_height - cylinder_top_distance_from_rect_top - slit_height / 2)))

# Step 5: Position the slit to extend through the entire height of the rectangle from the top surface down to a specified depth
slit_depth = 0.196132
slit_extension = rect_height - slit_depth
final_slit = slit

# Combine all parts into a single assembly
assembly = Assembly()
assembly.add(rect, name="rect", color=Color("blue"))
assembly.add(cylinder, name="cylinder", color=Color("red"))
assembly.add(hole, name="hole", color=Color("green"))
assembly.add(final_slit, name="slit", color=Color("yellow"))

# Cut out the hole and slit from the rectangle
result = rect.cut(hole).cut(final_slit)

# Export the result as an STL file
result.val().exportStl("Const.stl")