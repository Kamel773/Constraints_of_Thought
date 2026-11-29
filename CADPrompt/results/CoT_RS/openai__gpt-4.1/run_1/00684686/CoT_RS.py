import cadquery as cq

# Step 1: Create the main rectangular plate
length = 0.231564
width = 0.028954
height = 0.926255
plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Define the inner rectangle (hole) dimensions
hole_length = 0.231564 / 4   # 0.057891
hole_width = 0.028954 / 4    # 0.0072385
# But user provided: 0.12897 (length), 0.479215 (height), which seems inconsistent with being 1/4th
# Based on the prompt, let's use the provided values for the hole
hole_length = 0.12897
hole_height = 0.479215

# Step 3: Positioning the hole
# The bottom face of the plate is at z=0
# The smaller rectangle should be offset 0.005463 units from the bottom
hole_offset_from_bottom = 0.005463
hole_depth = height - hole_offset_from_bottom  # Cut through the remaining height

# Center the hole left/right (x/y)
hole_center_x = 0  # Centered on X
hole_center_y = 0  # Centered on Y
hole_center_z = hole_offset_from_bottom  # The bottom of the hole is this far from bottom

# Step 4: Cut the rectangular hole
result = (
    plate.faces('>Z')
    .workplane(origin=(hole_center_x, hole_center_y, -height/2 + hole_offset_from_bottom))
    .rect(hole_length, hole_height)
    .cutBlind(-hole_depth)
)

# Step 5: Translate the part
result = result.translate((-0.050509, -0.014477, 0.286873))

# Export to STL
result.val().exportStl("CoT_RS.stl")