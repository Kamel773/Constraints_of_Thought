import cadquery as cq

# Parameters
diameter_outer = 0.702675
wall_thickness = 0.049281
height = 0.75

diameter_inner = diameter_outer - 2 * wall_thickness

# Step 1: Create the outer cylinder (pipe body)
outer_cylinder = cq.Workplane("XY").circle(diameter_outer / 2).extrude(height)

# Step 2: Create the inner cylinder to hollow out the pipe
inner_cylinder = cq.Workplane("XY").circle(diameter_inner / 2).extrude(height)

# Step 3: Subtract inner from outer to get hollow pipe
pipe = outer_cylinder.cut(inner_cylinder)

# Step 4: Create the cutting box (sector removal)
# Box dimensions: width = diameter_outer, height = diameter_outer, depth = height
box_width = diameter_outer
box_height = diameter_outer
box_depth = height

# Step 5: Position the box so it intersects the pipe, removing a sector
# Center the box along Y/Z, shift along X so it covers half the pipe
# The box center_x = pipe center_x + diameter_outer/2
# In CQ, by default box is centered, so we translate by +diameter_outer/2 along X
cut_box = (
    cq.Workplane("XY")
    .box(box_width, box_height, box_depth, centered=(True, True, True))
    .translate((diameter_outer/2, 0, box_depth/2 - height/2))  # shift along X; align with pipe in Z
)

# Step 6: Subtract the box from the pipe to create the open sector
final_object = pipe.cut(cut_box)

# Export the result
final_object.val().exportStl("Const.stl")