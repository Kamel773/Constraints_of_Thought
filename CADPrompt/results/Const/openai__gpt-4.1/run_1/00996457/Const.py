import cadquery as cq

# Step 1: Define centers for overlapping circles
center1 = (0, 0)
center2 = (0.260308, 0)

# Step 2 & 3: Draw the two large overlapping circles
radius_large = 0.489821

# Step 4: Union the two large circles to form the main 2D profile
profile2d = (
    cq.Workplane('XY')
    .moveTo(*center1).circle(radius_large)
    .moveTo(*center2).circle(radius_large)
)

# --- FIX: Use .consolidateWires().close().faces() directly, avoid .union(), which doesn't work on wires ---

main_face = profile2d.consolidateWires().close().faces().val()
main_wp = cq.Workplane('XY').add(main_face)

# Step 5 & 6: Draw the two small circles for cutouts (holes)
radius_small = 0.319623
cutout = (
    cq.Workplane('XY')
    .moveTo(*center1).circle(radius_small)
    .moveTo(*center2).circle(radius_small)
)

# Step 6: Extrude cutout circles to make holes for cutting
cutout_solids = cutout.extrude(0.01)  # Thin extrusion for cutting

# Step 7: Subtract the two small circles from the main profile
final_profile = main_wp.cut(cutout_solids)

# Step 8: Extrude the resulting 2D shape to form the 3D object
height = 0.006808
result = final_profile.extrude(height)

# Export as STL
result.val().exportStl("Const.stl")