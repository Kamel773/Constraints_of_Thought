import cadquery as cq

# Parameters
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
num_holes = 3
hole_spacing = 0.195652
first_hole_offset = 0.433378

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, height)
    .extrude(width)
)

# Calculate hole positions
hole_centers = []
for i in range(num_holes):
    # Holes aligned along the height, positioned towards one side (from left edge)
    x = -length / 2 + first_hole_offset
    # The y coordinate for the first hole: start from -height/2 (bottom), move up by spacing for each hole
    y = -height / 2 + i * hole_spacing
    z = width / 2  # Holes go through the width, so hole is centered in width
    hole_centers.append((x, y))

# Drill holes through the block
for (x, y) in hole_centers:
    result = (
        result.faces(">Z")
        .workplane(origin=(0, 0, 0))
        .center(x, y)
        .hole(hole_diameter)
    )

# Export the result
result.val().exportStl("MCTS.stl")