import cadquery as cq

# Step 1: Define dimensions
outer_diameter = 0.702675
wall_thickness = 0.049281
length = 0.75

# Step 2: Compute inner diameter
inner_diameter = outer_diameter - 2 * wall_thickness

# Step 3: Create the outer cylinder
outer_cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(length)

# Step 4: Hollow out the cylinder
hollow_cylinder = outer_cylinder.faces("<Z").workplane().circle(inner_diameter / 2).cutThruAll()

# Step 5: Create the box for cutting
box_height = outer_diameter  # Y axis
box_depth = outer_diameter   # X axis
box_width = length          # Z axis (extrude direction)
# Box is created centered on the world origin
cut_box = cq.Workplane("XY").box(box_depth, box_height, box_width, centered=(True, True, True))

# Step 6: Position the box so its center z/y matches the cylinder, no x shift needed since both are centered
# But to cut out a sector, we need to move the box along X so it covers a portion of the pipe
# Let's shift the box in +X so its face is tangent to the cylinder center
cut_box = cut_box.translate((outer_diameter / 4, 0, 0))

# Step 7: Cut the box from the hollow cylinder
result = hollow_cylinder.cut(cut_box)

# Export
result.val().exportStl("Const.stl")