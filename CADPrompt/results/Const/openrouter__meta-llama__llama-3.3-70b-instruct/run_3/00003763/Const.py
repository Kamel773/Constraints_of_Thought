from cadquery import cq

# Step 1: Create the first cylinder
height_1 = 0.248985
radius_1 = 0.192096 / 2
cylinder_1 = cq.Workplane("XY").circle(radius_1).extrude(height_1)

# Step 2: Create the second cylinder
height_2 = 0.220645
radius_2 = 0.13302 / 2
cylinder_2 = (cq.Workplane("XY")
                 .circle(radius_2)
                 .extrude(height_2)
                 .translate((0, 0, height_1)))

# Step 3: Create the third cylinder
height_3 = 0.070261
radius_3 = 0.250707 / 2
cylinder_3 = (cq.Workplane("XY")
                 .circle(radius_3)
                 .extrude(height_3)
                 .translate((0, 0, height_1 + height_2)))

# Step 4: Create the small circular cut-out
height_cut = 0.539891
radius_cut = 0.098666 / 2
cut_out = (cq.Workplane("XY")
             .circle(radius_cut)
             .extrude(height_cut))

# Step 5: Combine all cylinders and subtract the cut-out to form the final object
assembly = cylinder_1.union(cylinder_2).union(cylinder_3)
object = assembly.cut(cut_out)

# Export the final object as an STL file
result = object.val()
result.exportStl("Const.stl")