import cadquery as cq

# Dimensions
rect_width = 1.30586
rect_height = 0.616516
triangle_height = 1.25576 - rect_height  # 0.639244
cut_tri_base = 0.019678
cut_tri_height = 0.101205
extrude_height = 0.023051

# Start 2D sketch on XY plane
sketch = (
    cq.Workplane("XY")
    # Draw base rectangle with lower left at (0,0)
    .rect(rect_width, rect_height, forConstruction=False)
    # Draw isosceles triangle on top
    .moveTo(-rect_width/2, rect_height/2)
    .lineTo(0, rect_height/2 + triangle_height)  # apex of triangle
    .lineTo(rect_width/2, rect_height/2)
    .close()
    .translate((rect_width/2, rect_height/2, 0))  # Shift so lower-left is at (0,0)
)

# Cut triangle bottom-left
cut_tri_left = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (cut_tri_base, 0),
        (0, cut_tri_height),
        (0, 0)
    ]).close()
)
# Cut triangle bottom-right
cut_tri_right = (
    cq.Workplane("XY")
    .polyline([
        (rect_width, 0),
        (rect_width - cut_tri_base, 0),
        (rect_width, cut_tri_height),
        (rect_width, 0)
    ]).close()
)

# Extrude main profile
profile = sketch.extrude(extrude_height)

# Cut triangle bottom-left (positioned at Z=0)
profile = profile.cut(cut_tri_left.extrude(extrude_height))
# Cut triangle bottom-right (positioned at Z=0)
profile = profile.cut(cut_tri_right.extrude(extrude_height))

# Rotate by -90 deg around Z (about origin), then translate to target center
solid = (
    profile
    .rotate((0, 0, 0), (0, 0, 1), -90)
    .translate((0.605354, -0.75, 0))
)

# Export
solid.val().exportStl("Const.stl")