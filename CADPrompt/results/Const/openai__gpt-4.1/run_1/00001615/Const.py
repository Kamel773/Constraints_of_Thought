import cadquery as cq

# Step 1: Create the main cylinder
cyl_height = 1.5
cyl_diameter = 0.6
cyl_radius = cyl_diameter / 2
cylinder = cq.Workplane('XY').circle(cyl_radius).extrude(cyl_height)

# Step 2: Define the rectangular cutout dimensions
rect_length = 0.235  # along x-axis
rect_width = cyl_diameter  # along y-axis
rect_height = 0.292  # vertical (z)

# Step 3: Position the cutout at the top center of the cylinder
# The top of the cylinder (z) is at +cyl_height/2 (CQ extrudes symmetrically when using center=True, but default is bottom at 0)
# So, extrude from (z = cyl_height - rect_height) up by rect_height
# Align the rectangle so that its center_x and center_y = 0, and its top face is at z = cyl_height
# Thus, its bottom face is at z = cyl_height - rect_height
# We'll use a workplane offset to that position
cutout = (
    cq.Workplane('XY')
    .workplane(offset=cyl_height - rect_height)
    .center(0, 0)
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Step 4: Alignments are handled: rect_width == cylinder diameter, rect_length along x-axis

# Step 5: Subtract the cutout from the cylinder
result = cylinder.cut(cutout)

# Save the result as STL
result.val().exportStl("Const.stl")