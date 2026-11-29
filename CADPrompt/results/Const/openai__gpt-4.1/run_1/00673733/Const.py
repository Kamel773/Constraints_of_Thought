import cadquery as cq

# Parameters
diameter = 0.249945
height = 0.75
offset_z = 0.125404

# Step 1: Create the first base cylinder
top_cylinder = cq.Workplane("XY").circle(diameter / 2).extrude(height)

# Step 2: Create the second cylinder, offset along the Z-axis
sub_cylinder = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(height)
    .translate((0, 0, offset_z))
)

# Step 3: Subtract the second cylinder from the first to make the crescent
crescent = top_cylinder.cut(sub_cylinder)

# Step 4: Translate the crescent to center it in Y direction
crescent_centered = crescent.translate((0, -height / 2, 0))

# Export the result
crescent_centered.val().exportStl("Const.stl")