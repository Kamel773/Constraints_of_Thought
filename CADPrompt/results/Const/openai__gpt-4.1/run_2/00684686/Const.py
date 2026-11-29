import cadquery as cq

# Step 1: Define base plate dimensions
length = 0.231564  # X direction
width = 0.028954   # Y direction
height = 0.926255  # Z direction

# Step 2: Define hole (rectangular cut-out) dimensions
hole_length = 0.12897   # X direction
hole_height = 0.479215  # Z direction (since plate is extruded along Z)
hole_offset_bottom = 0.005463  # Gap from bottom of base to bottom of hole

# Step 3: Compute hole position (centered along Y, offset from bottom in Z)
hole_center_x = 0  # The hole is centered along X-axis (same as base)
hole_center_y = 0  # Centered along Y-axis (width)
hole_center_z = -height/2 + hole_offset_bottom + hole_height/2  # CQ's workplane origin is at the center of the object

# Step 4: Create the base plate
base = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Step 5: Create the rectangular hole as a solid for cutting
# The 'extrude' method does NOT take a 'centered' keyword argument. To extrude from workplane, offset workplane before extrusion.
hole = (
    cq.Workplane("XY")
    .center(hole_center_x, hole_center_y)
    .transformed(offset=(0, 0, hole_center_z))
    .rect(hole_length, width - 0.0001)  # Slightly less than the plate width to ensure through cut
    .extrude(hole_height)
)

# Step 6: Cut the hole from the base plate
part = base.cut(hole)

# Step 7: Translate the entire part to the specified position
translation_vector = (-0.050509, -0.014477, 0.286873)
final_part = part.translate(translation_vector)

# Export to STL
final_part.val().exportStl("Const.stl")