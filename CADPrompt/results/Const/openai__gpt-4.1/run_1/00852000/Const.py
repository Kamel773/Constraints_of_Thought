import cadquery as cq

# Parameters (all units are assumed consistent)
SQ_SIZE = 0.830095
SQ_HEIGHT = 0.1703531
INNER_SQ_SIZE = 0.676879
INNER_SQ_DEPTH = 0.105467
CENTER_CYL_DIA = 0.327945
CENTER_CYL_HEIGHT = 0.105467
CORNER_CYL_DIA = 0.25606
CORNER_CYL_HEIGHT = 0.094448

# Calculate offsets for corner circles
# Distance from each edge = (SQ_SIZE - CORNER_CYL_DIA)/2
CORNER_OFFSET = (SQ_SIZE - CORNER_CYL_DIA) / 2

# 1. Create the square base
base = cq.Workplane("XY").rect(SQ_SIZE, SQ_SIZE)

# 2. Extrude the square base
block = base.extrude(SQ_HEIGHT)

# 3. Hollow out inside by cutting a centered smaller square pocket (from the top, NOT through)
pocket = (
    cq.Workplane("XY")
    .rect(INNER_SQ_SIZE, INNER_SQ_SIZE)
    .extrude(INNER_SQ_DEPTH)
)
solid = block.cut(pocket.translate((0, 0, SQ_HEIGHT - INNER_SQ_DEPTH)))

# 4. Create a small circular extrusion at the center of the bottom face
center_cyl = (
    cq.Workplane("XY")
    .circle(CENTER_CYL_DIA / 2)
    .extrude(CENTER_CYL_HEIGHT)
)
solid = solid.union(center_cyl)

# 5 & 6. Create four corner circles, extruded slightly less than the thickness, on the top face
corner_centers = [
    (+CORNER_OFFSET, +CORNER_OFFSET),  # Top right
    (-CORNER_OFFSET, +CORNER_OFFSET),  # Top left
    (-CORNER_OFFSET, -CORNER_OFFSET),  # Bottom left
    (+CORNER_OFFSET, -CORNER_OFFSET),  # Bottom right
]
for (x, y) in corner_centers:
    corner_cyl = (
        cq.Workplane("XY")
        .moveTo(x, y)
        .circle(CORNER_CYL_DIA / 2)
        .extrude(CORNER_CYL_HEIGHT)
        .translate((0, 0, SQ_HEIGHT))
    )
    solid = solid.union(corner_cyl)

# Export the result
solid.val().exportStl("Const.stl")