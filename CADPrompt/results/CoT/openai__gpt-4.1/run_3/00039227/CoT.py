import cadquery as cq

# Step 1: Create the main cylinder
cylinder_diameter = 1.27949
cylinder_height = 1.0  # You can adjust the height as needed

# Step 2: Create the rectangle to cut out (empty rectangle in the center)
rect_length = 0.787604
rect_width = 0.506095
rect_height = cylinder_height + 0.1  # Slightly taller to ensure a complete cut-through

# Build the cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Cut the central rectangle (slot) through the cylinder
# Correct faces() selector: use face syntax like "+Z"
result = (
    result
    .faces("+Z").workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)
    .rect(rect_length, rect_width)
    .cutBlind(-rect_height)
)

# Export the result as STL
result.val().exportStl("CoT.stl")
