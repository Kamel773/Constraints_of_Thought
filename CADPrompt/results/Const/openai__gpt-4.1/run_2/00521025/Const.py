import cadquery as cq

# Step 1: Create the main rectangular prism as the base object.
length = 1.0
width = 0.1
height = 1.25

prism = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height)
)

# Step 2: Slightly extrude the prism in the height direction for added thickness.
# (We interpret this as making the prism slightly taller)
height_new = height + 0.05
prism = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height_new)
)

# Step 3: Define the internal rectangular hole's dimensions to fit within the prism.
hole_length = 0.5
hole_width = 0.1  # matches the width of the prism
hole_height = 0.075

# Step 4: Position the hole so it is centered along the length and width, and set the bottom face 0.25 units above the prism's base.
hole_center_x = 0.0
hole_center_y = 0.0
hole_bottom_z = 0.25
hole_center_z = hole_bottom_z + hole_height / 2.0

hole = (
    cq.Workplane("XY")
    .center(hole_center_x, hole_center_y)
    .workplane(offset=hole_bottom_z)
    .rect(hole_length, hole_width, centered=True)
    .extrude(hole_height)
)

# Step 5: Subtract the hole from the prism to form the through-cut.
solid = prism.cut(hole)

# Step 6: Translate the entire structure slightly for improved visualization.
solid = solid.translate((0.5, 0, 0.5))

# Export as STL
solid.val().exportStl("Const.stl")