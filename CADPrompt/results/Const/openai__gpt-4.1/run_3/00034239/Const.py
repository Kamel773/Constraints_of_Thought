import cadquery as cq

# Step 1: Define dimensions
length = 1.5
width = 1.2
height = 0.15

# Step 2: Define center position for central hole
center_x = length / 2
center_y = width / 2

# Step 3: Central large hole
center_hole_diameter = 0.675

# Step 4: Small holes y-position (aligned with center)
small_hole_y = center_y
small_hole_diameter = 0.1968

# Step 5: Left hole position
left_hole_offset = 0.033
left_hole_x = left_hole_offset + small_hole_diameter / 2
left_hole_y = small_hole_y

# Step 6: Right hole position
right_hole_x = length - left_hole_offset - small_hole_diameter / 2
right_hole_y = small_hole_y

# Step 7: Build the base
plate = (cq.Workplane("XY")
         .box(length, width, height))

# Cut central hole
plate = (plate.faces("+Z").workplane(centerOption="CenterOfBoundBox")
         .center(0, 0)
         .hole(center_hole_diameter))

# Cut left small hole
plate = (plate.faces("+Z").workplane(centerOption="CenterOfBoundBox")
         .center(left_hole_x - center_x, left_hole_y - center_y)
         .hole(small_hole_diameter))

# Cut right small hole
plate = (plate.faces("+Z").workplane(centerOption="CenterOfBoundBox")
         .center(right_hole_x - center_x, right_hole_y - center_y)
         .hole(small_hole_diameter))

# Export to STL
plate.val().exportStl("Const.stl")