import cadquery as cq
outer_diameter = 0.533654
height = 0.75
wall_thickness = 0.017308
bottom_hole_diameter = 0.090144
bottom_hole_depth = 0.034616
outer_radius = outer_diameter / 2
inner_radius = outer_radius - wall_thickness
# Step 1: Hollow cylinder
result = cq.Workplane("XY").circle(outer_radius).circle(inner_radius).extrude(height)
# Step 2: Close bottom with a solid disk filling the inner hole
result = result.faces("<Z").workplane().circle(inner_radius).extrude(-wall_thickness)
# Step 3: Add tiny hollow circle (hole) at center of bottom face
result = result.faces("<Z").workplane().circle(bottom_hole_diameter/2).cutBlind(bottom_hole_depth)
result.val().exportStl("MCTS_with_Const.stl")