import cadquery as cq

length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
cutout_diameter = 0.195965
cutout_radius = cutout_diameter / 2
cutout_offset_from_left = 0.228625

# Create base solid
tag = cq.Workplane("XY").rect(length, width).extrude(height)

# Instead of trying to fillet only two edges (which may not be possible, causing StdFail_NotDone),
# fillet all vertical edges. These are the edges parallel to Z of the extruded rectangle.
tag = tag.edges("|Z").fillet(fillet_radius)

cutout_center_x = -length/2 + cutout_offset_from_left
cutout_center_y = width/2 - fillet_radius - cutout_radius

final = tag.faces("<Z").workplane(origin=(cutout_center_x, cutout_center_y)).hole(cutout_diameter)

final.val().exportStl("MCTS_with_CoT.stl")