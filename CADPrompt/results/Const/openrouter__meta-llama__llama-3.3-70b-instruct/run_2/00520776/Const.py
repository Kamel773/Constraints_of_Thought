from cadquery import cq

# Step 1: Draw the outer circle for the cylinder's base.
diameter = 1.5
outer_circle = cq.Workplane('XY').circle(diameter/2)

# Step 2: Perform a positive extrusion to form the cylinder.
height = 0.381001
cylinder = outer_circle.extrude(height)

# Step 3: Draw a smaller circle within the center of the outer circle for the hole.
diameter_hole = 0.060198
hole = cq.Workplane('XY').circle(diameter_hole/2)

# Step 4: Negatively extrude the smaller circle to create the hole through the cylinder.
height_hole = height
cylinder_with_hole = cylinder.cut(hole.extrude(height_hole))

cylinder_with_hole.val().exportStl("Const.stl")