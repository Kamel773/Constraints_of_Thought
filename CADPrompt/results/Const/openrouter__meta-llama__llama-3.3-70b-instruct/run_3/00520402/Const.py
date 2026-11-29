from cadquery import cq

# Step 1: Create a hollow cylinder with specified dimensions
height = 0.75
outer_diameter = 0.078575
inner_diameter = 0.058318
result = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height).faces("<Z").circle(inner_diameter / 2).extrude(-height)

# Step 3: Cut a semi-circular shape from the middle of the cylinder
cut_diameter = 0.078654
cut_position = "middle"
cut_shape = "semi_circular"
result = result.faces("<Z").workplane().moveTo(0, 0).circle(cut_diameter / 2).extrude(-height / 2)

# Step 4: Rotate and position the cut to achieve the desired shape and orientation
cut_rotation = 90
cut_alignment = "center"
result = result.rotate((0, 0, 0), (0, 0, 1), cut_rotation)

# Export the result as an STL file
result.val().exportStl("Const.stl")