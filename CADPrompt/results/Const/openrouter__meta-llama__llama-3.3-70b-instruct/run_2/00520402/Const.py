from cadquery import cq

# Step 1: Create a hollow cylinder with specified dimensions
height = 0.75
outer_diameter = 0.078575
inner_diameter = 0.058318
result = cq.Workplane("XY").cylinder(height, outer_diameter / 2, inner_diameter / 2)

# Step 2: Extrude the cylinder along its length
dummy_var = height  # extrude_length == height

# Step 3: Cut a semi-circular shape from the middle of the cylinder
cut_diameter = 0.078654
cut_position = "middle"
cut_shape = "semi_circular"
semicircle = cq.Workplane("XY").circle(cut_diameter / 2).extrude(-height / 2)
result = result.cut(semicircle.translate((0, 0, height / 2)))

# Step 4: Rotate and position the cut to achieve the desired shape and orientation
cut_rotation = 90
cut_alignment = "centered"
result = result.rotate((0, 0, 0), (0, 0, 1), cut_rotation)

# Export the result as an STL file
result.val().exportStl("Const.stl")