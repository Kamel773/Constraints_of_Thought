from cadquery import cq

# Step 1: Create a rectangular prism with specified dimensions.
length = 1.0
width = 0.1
height = 1.25
prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Extrude the rectangular prism slightly.
ext_length = 1.0
ext_width = 0.1
ext_height = 1.5
extruded_prism = prism.faces("+Z").workplane().rect(ext_length, ext_width).extrude(ext_height - height)

# Step 3: Create a rectangular hole with specified dimensions.
hole_length = 0.5
hole_width = 0.1
hole_height = 0.075
hole = cq.Workplane("XY").rect(hole_length, hole_width).extrude(hole_height)

# Step 4: Position the hole centered horizontally and close to the bottom of the prism.
hole_center_x = 0.5
hole_bottom_y = 0.25
hole = hole.translate((hole_center_x - length/2, -hole_bottom_y - hole_height/2, -height + hole_height))

# Step 5: Translate the entire structure for better positioning and visualization.
translated_x = 0.5
translated_y = 0.5
translated_z = 0.5
result = extruded_prism.cut(hole).translate((translated_x, translated_y, translated_z))

# Export the result as an STL file.
result.val().exportStl("Const.stl")