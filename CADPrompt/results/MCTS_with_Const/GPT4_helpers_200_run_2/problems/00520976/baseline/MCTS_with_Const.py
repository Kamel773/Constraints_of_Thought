import cadquery as cq
# Step 1: Create main square base and extrude
main_size = 0.75
main_height = 0.25
result = cq.Workplane("XY").rect(main_size, main_size).extrude(main_height)
# Step 2: Cut small square at top-right corner
small_size = 0.15
cut_depth = 0.5
# The main body's top face upper-right corner is at (main_size/2, main_size/2, main_height)
# Position small square so its top-right corner matches that point:
# Its center is offset by (-small_size/2, -small_size/2) from the top-right corner
small_center_x = (main_size/2) - (small_size/2)
small_center_y = (main_size/2) - (small_size/2)
result = result.faces("+Z").workplane(centerOption="CenterOfMass").transformed(offset=(small_center_x, small_center_y, 0)).rect(small_size, small_size).cutBlind(-cut_depth)
# Step 3: Export STL
result.val().exportStl("MCTS_with_Const.stl")