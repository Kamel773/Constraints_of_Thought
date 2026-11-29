from cadquery import cq

cq = cq

# Step 1: Create a cylinder with specified dimensions.
cylinder = cq.Workplane("XY").circle(1.31858 / 2).extrude(0.468766)

cylinder_height = 0.468766
cylinder_diameter = 1.31858

# Step 2: Create a rectangular prism with specified dimensions.
prism = (
    cq.Workplane("XY")
    .rect(1.5, 0.1875)
    .extrude(0.075)
)

prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075

# Step 3: Position the rectangular prism on top of the cylinder.
prism = prism.translate((0, 0, cylinder_height / 2 + prism_height / 2))

cylinder_center = (0, 0, cylinder_height / 2)
prism_center = (0, 0, cylinder_height + prism_height / 2)

cylinder_top = cylinder_height
prism_bottom = cylinder_height / 2 + prism_height / 2

# Step 4: Combine the cylinder and prism into a single object.
object = cylinder.union(prism)

# Export the object as an STL file.
object.val().exportStl("Const.stl")