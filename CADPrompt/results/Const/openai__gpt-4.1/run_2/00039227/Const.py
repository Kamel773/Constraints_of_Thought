import cadquery as cq

# Parameters
cylinder_diameter = 1.27949
cylinder_height = 1.27949  # Not specified, so use diameter as height for a 'solid' cylinder
rect_length = 0.787604
rect_width = 0.506095

# Step 1: Create a solid cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Step 2: Define a rectangle at the center of the top face
# Step 3: Extrude the rectangle through the full cylinder
rect_cutout = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(rect_length, rect_width, centered=True)
    .extrude(cylinder_height)
)

# Step 4: Subtract the extruded rectangle from the cylinder
final_object = cylinder.cut(rect_cutout)

# Export to STL
final_object.val().exportStl("Const.stl")