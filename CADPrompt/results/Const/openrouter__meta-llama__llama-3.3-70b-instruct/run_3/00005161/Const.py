from cadquery import cq

# Step 1: Create the first cylinder with specified dimensions
cylinder1 = cq.Workplane("XY").circle(0.38527 / 2).extrude(0.256849)

# Step 2 & 3: Position and define the dimensions of the second cylinder
cylinder2 = cq.Workplane("XY").circle(0.256849 / 2).extrude(0.493151)

# Step 4: Combine the two cylinders into a single CAD object, with the second cylinder at the center of the first cylinder's base
cylinder = cylinder1.union(cylinder2.translate(cq.Vector(0, 0, 0.256849)))

cylinder.val().exportStl("Const.stl")