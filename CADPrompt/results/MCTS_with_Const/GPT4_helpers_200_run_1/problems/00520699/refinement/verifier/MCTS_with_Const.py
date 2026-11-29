import cadquery as cq
# Review of previous feedback: the checker measured the wrong cylinder height (should be 0.0375) and rectangle dimensions (should be 0.691425 x 0.093715 x 0.02625). Also, the solids were not fused (should be a single solid). Let's correct the rectangle extrusion and placement, ensure union, and verify the heights/dimensions.

# Parameters
base_diameter = 0.15
base_height = 0.0375
rectangle_length = 0.691425
rectangle_width = 0.093715
rectangle_height = 0.02625

# Step 1: Base cylinder
thermometer = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)

# Step 2: Rectangle (body)
# Place rectangle with its short side (width) tangent to the cylinder's top edge, aligned along X axis
# The rectangle sits on top of the XY plane (z=0), so its base is at z=0
# Position: rectangle's short face (width) is tangent to the cylinder at x=base_diameter/2, so its center is at x=(base_diameter/2)+(rectangle_length/2)
rect_center_x = (base_diameter / 2) + (rectangle_length / 2)
rect_center_y = 0
rect_center_z = rectangle_height / 2  # Rectangle sits on the same plane as the cylinder base

rectangle = (
    cq.Workplane('XY')
    .transformed(offset=(rect_center_x, rect_center_y, rect_center_z))
    .box(rectangle_length, rectangle_width, rectangle_height, combine=False)
)

# Step 3: Union the two parts so it's a single solid
thermometer = thermometer.union(rectangle)

# Step 4: Rotate the assembly as requested (rotate about Y by 90 deg)
thermometer = thermometer.rotate((0,0,0), (0,1,0), 90)

# Export
result = thermometer
result.val().exportStl("MCTS_with_Const.stl")
