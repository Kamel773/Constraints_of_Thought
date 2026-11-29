import cadquery as cq

# UNVERIFIED: Cylinder wall thickness and closed bottom are correct per the request and do not need revision
# FAIL: The tiny hollow circle (hole) at the bottom was cut from the wrong face (top instead of bottom)
# This revision ensures the small hollow circle is cut from the true bottom face, after the bottom disk is added

outer_diameter = 0.533654
height = 0.75
wall_thickness = 0.017308
bottom_hole_diameter = 0.090144
bottom_hole_depth = 0.034616

outer_radius = outer_diameter / 2
inner_radius = outer_radius - wall_thickness

# Step 1: Hollow cylinder
cyl = cq.Workplane("XY").circle(outer_radius).circle(inner_radius).extrude(height)

# Step 2: Close bottom with a solid disk (make sure to close at Z=0)
cyl = cyl.faces("<Z").workplane().circle(inner_radius).extrude(-wall_thickness)

# Step 3: Add tiny hollow circle (hole) at center of bottom face
# Cut the hole from the *bottom* face, so the depth is correct
cyl = cyl.faces("<Z").workplane().circle(bottom_hole_diameter/2).cutBlind(bottom_hole_depth)

result = cyl
result.val().exportStl("MCTS_with_Const.stl")
