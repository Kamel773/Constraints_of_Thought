import cadquery as cq

# Step 1: Create the base rectangle (plate)
length = 0.231564
width = 0.028954
height = 0.926255
plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Define the inner rectangle (hole)
hole_length = 0.231564 / 4  # 0.057891
hole_width = 0.028954 / 4   # 0.0072385
# Use the provided dimensions instead of computed ones (per prompt)
hole_length = 0.12897  # length (X direction)
hole_height = 0.479215  # height (Z direction)

clearance = 0.005463  # Space from the bottom

# Step 3: Position the rectangle at the bottom with clearance
hole_center_z = clearance + hole_height / 2  # Distance from base to hole center

# Place the hole centered in X and Y within the plate
hole_center_x = 0
hole_center_y = 0

# Step 4: Cut the hole
result = (
    plate.faces('>Z')
    .workplane(origin=(0, 0, -height))
    .center(hole_center_x, hole_center_y)
    .transformed(offset=(0, 0, hole_center_z))
    .rect(hole_length, width)  # width matches the plate's width; hole spans full width
    .cutBlind(hole_height)
)

# Step 5: Translate the part
translated_result = result.translate((-0.050509, -0.014477, 0.286873))

# Step 6: Export to STL
translated_result.val().exportStl("CoT.stl")