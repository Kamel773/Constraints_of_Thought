import cadquery as cq

# Parameters
length = 0.75
width = 0.375
height = 0.015611
hole_diameter = 0.09375
padding = 0.015625

# Step 1: Create the rectangle in the XY plane
plate = (
    cq.Workplane("XY")
    .rect(length, width)

    # Step 2: Extrude to specified height
    .extrude(height)
)

# Step 3: Calculate hole center position (top right corner, offset by padding and hole radius)
hole_center_x = (length / 2) - padding - (hole_diameter / 2)
hole_center_y = (width / 2) - padding - (hole_diameter / 2)

# Step 4: Add through hole at calculated position
result = (
    plate
    .faces(">Z")
    .workplane()
    .center(hole_center_x, hole_center_y)
    .hole(hole_diameter, height)
)

# Export as STL
result.val().exportStl("Const.stl")