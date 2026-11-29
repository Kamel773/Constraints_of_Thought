import cadquery as cq

# Dimensions (in units)
outer_diameter = 0.702675
wall_thickness = 0.049281
cylinder_height = 0.75

inner_diameter = outer_diameter - 2 * wall_thickness

# Step 1: Create the outer cylinder
cylinder_outer = cq.Workplane("XY").circle(outer_diameter/2).extrude(cylinder_height)

# Step 2: Create the inner cylinder (concentric)
cylinder_inner = cq.Workplane("XY").circle(inner_diameter/2).extrude(cylinder_height)

# Step 3: Subtract inner from outer to get hollow pipe
pipe_body = cylinder_outer.cut(cylinder_inner)

# Step 4: Create the rectangular box to remove a sector
# Box dimensions: width = cylinder_height, height = outer_diameter, depth = outer_diameter
box_width = cylinder_height
box_height = outer_diameter
box_depth = outer_diameter

# The box will be centered in Y and Z, and placed such that it intersects the pipe cross-section.
# We'll align it so that its long axis matches the Z (height) axis of the pipe.
# Place the box so its X=0 face is at the pipe's center and extends in the +X direction.

# The center of the pipe body is at (0,0,box_width/2)
# To align the box, center Y and Z with the pipe. Since box is extruded along Z, center at Z = box_width/2
box_center_x = outer_diameter/2  # shift so the box starts at pipe axis and extends through one side
box_center_y = 0
box_center_z = box_width/2

cut_box = (
    cq.Workplane("XY")
    .box(box_depth, box_height, box_width, centered=(False, True, False))
    .translate((0, 0, 0))
    .translate((0, 0, 0))
)
# Now shift the box along X so its face is at X=0 and it extends through positive X
cut_box = cut_box.translate((0, 0, 0)) # actually, box is already at (0,0,0), face at X=0

# Step 6: Subtract the box from the hollow pipe to make the open pipe
final_object = pipe_body.cut(cut_box)

# Export the result
final_object.val().exportStl("Const.stl")