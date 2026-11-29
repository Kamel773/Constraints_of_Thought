import cadquery as cq

length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
cutout_diameter = 0.195965
cutout_offset_left = 0.228625

solid = cq.Workplane("XY").rect(length, width).extrude(height)

# Select the edges along Y direction for filleting (vertical sides)
solid = solid.edges("|Y").fillet(fillet_radius)

cutout_center_x = -length/2 + cutout_offset_left
cutout_center_y = width/2 - fillet_radius + 0.5*cutout_diameter

solid = solid.faces("<Z").workplane().center(cutout_center_x, cutout_center_y).hole(cutout_diameter)

solid.val().exportStl("MCTS_with_CoT.stl")