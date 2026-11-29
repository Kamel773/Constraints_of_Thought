import cadquery as cq

# Step 1: Sketch and extrude the base cylinder
base_diameter = 1.5
base_height = 0.06
result = (
    cq.Workplane("XY")
    .circle(base_diameter / 2)
    .extrude(base_height)
)

# Step 2: Sketch and extrude the second (inner) cylinder on top face, centered
inner_diameter = 0.75
inner_height = 0.375
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(inner_diameter / 2)
    .extrude(inner_height)
)

# Step 3: Cut the rectangle out of the first cylinder
# Rectangle dimensions
rect_length = 0.21  # Along X (length), points right
rect_width = 0.45   # Along Y (width)
rect_height = 2 * (base_height + inner_height)  # Tall enough to cut through everything

# Position rectangle: Right side of the inner cylinder, with padding from the outer cylinder's edge
# Center of inner cylinder is at X=0. The rectangle's left edge should be at:
# X = (inner_diameter / 2) + padding
padding = 0.12
outer_radius = base_diameter / 2
inner_radius = inner_diameter / 2

# The rectangle's X center = left edge + (rect_length / 2)
rect_x_center = (inner_radius + padding) + (rect_length / 2)
rect_y_center = 0

# We will cut the rectangle starting from the top, so workplane on the +Z face
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .center(rect_x_center, rect_y_center)
    .rect(rect_length, rect_width)
    .cutBlind(rect_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")