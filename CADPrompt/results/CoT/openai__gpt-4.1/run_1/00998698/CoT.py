import cadquery as cq
import math

# Step 1: Create the base rectangle
length = 0.5
width = 0.433013
thickness = 0.125
cut_size = 0.0625  # Length of triangle legs to cut off corners

# Start with a rectangle and immediately extrude to create a solid
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(thickness)
)

# Step 2: Cut off right triangles from each corner to make an octagon
# Coordinates of rectangle corners
corners = [
    ( length/2,  width/2),
    ( length/2, -width/2),
    (-length/2, -width/2),
    (-length/2,  width/2)
]

for x, y in corners:
    # For each corner, draw a right triangle and cut it out
    # The triangle will be at (x, y), extending inward along X and Y
    tri_pts = [
        (x, y),
        (x - math.copysign(cut_size, x), y),
        (x, y - math.copysign(cut_size, y))
    ]
    # Place triangle sketch on top face and cut downward
    base = (
        base.faces('>Z')
            .workplane(centerOption='CenterOfMass')
            .polyline(tri_pts).close()
            .cutBlind(-thickness)
    )

# Step 3: (Already extruded above)
# base is already a solid

# Step 4: Add two large regular hexagons on opposite ends
hex_diameter = 0.5
hex_radius = hex_diameter / 2
hex_height = 0.75

# Find the centers of the two ends (along X axis)
end_offset = (length / 2)

# Add hexagonal leg on +X end
hex1 = (
    cq.Workplane("XY")
    .workplane(offset=thickness)
    .center(end_offset, 0)
    .polygon(6, hex_diameter)
    .extrude(hex_height)
)

# Add hexagonal leg on -X end
hex2 = (
    cq.Workplane("XY")
    .workplane(offset=thickness)
    .center(-end_offset, 0)
    .polygon(6, hex_diameter)
    .extrude(hex_height)
)

# Step 5: Combine all parts
result = base.union(hex1).union(hex2)

# Export the result as STL
result.val().exportStl("CoT.stl")
