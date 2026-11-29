import cadquery as cq
import math

# Parameters
rect_width = 0.5
rect_height = 0.433013
surface_thickness = 0.125
leg_hex_diameter = 0.5
leg_hex_radius = leg_hex_diameter / 2
leg_hex_sides = 6
leg_height = 0.75

# Calculate triangle cut size to form regular octagon from rectangle
a = rect_width
b = rect_height
# Use minimum cut so octagon fits inside rectangle
# If this would be negative (octagon doesn't fit), use square approach
cut_len = (min(rect_width, rect_height) - min(rect_width, rect_height)/math.sqrt(2)) / 2

# Step 1: Draw rectangle and extrude to solid
surf = (
    cq.Workplane('XY')
    .rect(rect_width, rect_height)
    .extrude(surface_thickness)
)

# Step 2: Cut right-angle triangles from each corner to form octagon
half_w = rect_width / 2
half_h = rect_height / 2
corner_pts = [
    ( half_w,  half_h),
    (-half_w,  half_h),
    (-half_w, -half_h),
    ( half_w, -half_h)
]

for x, y in corner_pts:
    x_sign = -1 if x > 0 else 1
    y_sign = -1 if y > 0 else 1
    # Make triangle as a SOLID prism to actually cut from extruded surface
    tri = (
        cq.Workplane("XY")
        .moveTo(x, y)
        .polyline([
            (0, 0),
            (x_sign * cut_len, 0),
            (x_sign * cut_len, y_sign * cut_len),
            (0, 0)
        ])
        .close()
        .extrude(surface_thickness + 0.5)  # ensure triangle fully intersects surface
    )
    surf = surf.cut(tri)

# Step 3: Draw two regular hexagons (legs)
# Place hexagons on short edges (ends) of octagonal surface, along Y axis
leg_center_offset_y = half_h - cut_len
leg_z = surface_thickness / 2

# Hexagon center positions
hex1_center = (0,  leg_center_offset_y, leg_z)
hex2_center = (0, -leg_center_offset_y, leg_z)

# Step 4: Place hexagons symmetrically & aligned
leg1 = (
    cq.Workplane('XY')
    .moveTo(hex1_center[0], hex1_center[1])
    .polygon(leg_hex_sides, leg_hex_diameter)
    .extrude(leg_height)
)
leg2 = (
    cq.Workplane('XY')
    .moveTo(hex2_center[0], hex2_center[1])
    .polygon(leg_hex_sides, leg_hex_diameter)
    .extrude(-leg_height)
)

# Step 5: Combine all parts
result = surf.union(leg1).union(leg2)

# Export as STL
result.val().exportStl("Const.stl")