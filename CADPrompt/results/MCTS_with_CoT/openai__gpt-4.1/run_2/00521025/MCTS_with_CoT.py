import cadquery as cq
# Step 1: Create the base rectangle on XY plane
base = cq.Workplane("XY").rect(1, 0.1).extrude(1.25)
# Step 2: Define hole parameters
hole_length = 0.5
hole_width = 0.1
hole_height = 0.075
prism_length = 1
prism_width = 0.1
prism_height = 1.25
bottom_padding = 0.25
# Step 3: Calculate hole center position
hole_center_x = 0  # Centered horizontally
hole_center_y = 0  # Centered in width
hole_center_z = -prism_height/2 + bottom_padding + hole_height/2
# Step 4: Cut the hole
result = base.faces("<Z").workplane(origin=(0,0,0)).center(hole_center_x, hole_center_y).transformed(offset=(0,0,hole_center_z)).rect(hole_length, hole_width).cutBlind(hole_height)
# Step 5: Translate the whole object slightly for better visualization
result = result.translate((0.5, 0, 0.7))
# Export
result.val().exportStl("MCTS_with_CoT.stl")