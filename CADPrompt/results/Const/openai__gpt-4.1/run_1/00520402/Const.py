import cadquery as cq

# Dimensions
height = 0.75
outer_diameter = 0.078575
inner_diameter = 0.058318
cutter_diameter = 0.078654

# Step 1: Create the outer cylinder
tube_outer = cq.Workplane("XY").circle(outer_diameter/2).extrude(height)

# Step 2: Create the inner cylinder (for hollowing)
tube_inner = cq.Workplane("XY").circle(inner_diameter/2).extrude(height)

# Step 3: Subtract inner from outer to get hollow cylinder
hollow_cylinder = tube_outer.cut(tube_inner)

# Step 4: Create the cutting cylinder (for semi-circular cut)
# We'll make a full cylinder, then position and cut to get a semi-circular removal
cut_cylinder = cq.Workplane("XY").circle(cutter_diameter/2).extrude(height)

# Step 5: Center the cutting cylinder in XY, overlap Z (already default)
# Step 6: Rotate the cutting cylinder 90 degrees about X axis
cut_cylinder = cut_cylinder.rotate((0,0,0), (1,0,0), 90)

# Step 7: Translate along Y so only half (semi-circular) region remains inside
# Since the cutter is rotated, translation along Y moves its circular face into the tube.
cut_cylinder = cut_cylinder.translate((0, cutter_diameter/2, 0))

# Step 8: Subtract the cutter from the hollow cylinder
final_object = hollow_cylinder.cut(cut_cylinder)

# Export as STL
final_object.val().exportStl("Const.stl")