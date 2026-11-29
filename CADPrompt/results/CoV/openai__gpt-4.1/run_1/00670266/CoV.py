import cadquery as cq

length = 1.08869
width = 0.870954
height = 0.108869
fillet_r = 0.217746
hole_d = 0.195965
hole_offset_left = 0.228625

# 1. Make the basic extrusion (no fillet yet)
tag = cq.Workplane('XY').rect(length, width).extrude(height)

# 2. Apply fillet to vertical side edges (after extrusion, so solid exists)
tag = tag.edges('|Z').fillet(fillet_r)

# 3. Compute hole center
hole_x = -length/2 + hole_offset_left
hole_y = width/2 - fillet_r

# 4. Add the hole from the top face
tag = tag.faces('>Z').workplane().center(hole_x, hole_y).hole(hole_d)

# 5. Export as STL
tag.val().exportStl('CoV.stl')