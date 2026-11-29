import cadquery as cq

# Parameters
rect_width = 1.30586
rect_height = 0.616516
tri_total_height = 1.25576
extrude_height = 0.023051
corner_tri_base = 0.019678
corner_tri_height = 0.101205

# Derived values
triangle_height = tri_total_height - rect_height

# Top triangle base points
tri_left = (-rect_width/2, rect_height/2)
tri_right = (rect_width/2, rect_height/2)
tri_tip = (0, rect_height/2 + triangle_height)

# Bottom left triangle (for cutting)
bl_tri_pts = [
    (-rect_width/2, -rect_height/2),  # p1: bottom left corner
    (-rect_width/2 + corner_tri_base, -rect_height/2),
    (-rect_width/2, -rect_height/2 + corner_tri_height),
    (-rect_width/2, -rect_height/2)  # closing loop
]

# Bottom right triangle (for cutting)
br_tri_pts = [
    (rect_width/2, -rect_height/2),
    (rect_width/2 - corner_tri_base, -rect_height/2),
    (rect_width/2, -rect_height/2 + corner_tri_height),
    (rect_width/2, -rect_height/2)
]

# Build 2D profile using Workplane
result = (
    cq.Workplane("XY")
    # Draw rectangle
    .rect(rect_width, rect_height)
    # Attach isosceles triangle to the top
    .polyline([tri_left, tri_tip, tri_right, tri_left]).close()
    # Extrude BEFORE cuts to ensure a solid exists
    .extrude(extrude_height)
    # Cut bottom left triangle
    .cut(
        cq.Workplane("XY")
        .polyline(bl_tri_pts).close()
        .extrude(extrude_height)
    )
    # Cut bottom right triangle
    .cut(
        cq.Workplane("XY")
        .polyline(br_tri_pts).close()
        .extrude(extrude_height)
    )
    # Rotate -90 deg about Z
    .rotate((0,0,0), (0,0,1), -90)
    # Translate to desired position
    .translate((0.605354, -0.75, 0))
)

# Export as STL
result.val().exportStl("MCTS.stl")