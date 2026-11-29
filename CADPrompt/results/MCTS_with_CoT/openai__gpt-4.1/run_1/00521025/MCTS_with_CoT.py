import cadquery as cq
# Step 1: Create base rectangle
prism = cq.Workplane("XY").rect(1, 0.1).extrude(1.25)
# Step 3: Create hole sketch and cut
hole_length = 0.5
hole_width = 0.1
hole_height = 0.075
prism_length = 1
prism_height = 1.25
bottom_padding = 0.25
hole_center_y = 0  # centered in width
hole_center_x = 0  # centered in length
hole_center_z = -prism_height/2 + bottom_padding + hole_height/2
prism = prism.faces("-Z").workplane(origin=(0,0,0)).center(hole_center_x, hole_center_y).transformed(offset=(0,0,bottom_padding + hole_height/2)).rect(hole_length, hole_width).cutBlind(hole_height)
# Step: Translate for better visualization
prism = prism.translate((0,0,0.75))
prism.val().exportStl("MCTS_with_CoT.stl")