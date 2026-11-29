import cadquery as cq

block_length = 0.448905
block_width = 0.75
block_height = 0.136861
hole_length = 0.328467
hole_width = 0.229927
hole_fillet = 0.02
hole_spacing = 0.104015

hole_center_y = 0
total_hole_length = 2 * hole_length + hole_spacing
x_offset = (hole_length / 2) + (hole_spacing / 2)
hole_centers = [ -x_offset, x_offset ]

wp = cq.Workplane("XY")
wp = wp.rect(block_length, block_width)
for x in hole_centers:
    wp = wp.rect(hole_length, hole_width).translate((x, hole_center_y))
face = wp.extrude(block_height)
face = face.faces("<Z").edges("|Z and (<X or >X)").fillet(hole_fillet)
face.val().exportStl("MCTS_with_CoT.stl")