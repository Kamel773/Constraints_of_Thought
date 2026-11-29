import cadquery as cq
import math

# Parameters
rect_width = 1.30586
rect_height = 0.616516
triangle_height = 1.25576 - rect_height  # Height of the top triangle
corner_tri_base = 0.019678
corner_tri_height = 0.101205
extrude_height = 0.023051

# Start a 2D workplane and draw base rectangle with top triangle
wp = cq.Workplane("XY")

# Draw base rectangle and top triangle as a closed profile
pts = [
    (-rect_width/2, -rect_height/2),
    (rect_width/2, -rect_height/2),
    (rect_width/2, rect_height/2),
    (0, rect_height/2 + triangle_height),
    (-rect_width/2, rect_height/2),
]

# Draw the profile and extrude FIRST to get a solid
profile = wp.polyline(pts).close().extrude(extrude_height)

# Cut lower left corner triangle
ll_tri = [
    (-rect_width/2, -rect_height/2),
    (-rect_width/2 + corner_tri_base, -rect_height/2),
    (-rect_width/2, -rect_height/2 + corner_tri_height)
]
profile = profile.cut(
    cq.Workplane("XY").polyline(ll_tri + [ll_tri[0]]).close().extrude(extrude_height)
)

# Cut lower right corner triangle
lr_tri = [
    (rect_width/2, -rect_height/2),
    (rect_width/2 - corner_tri_base, -rect_height/2),
    (rect_width/2, -rect_height/2 + corner_tri_height)
]
profile = profile.cut(
    cq.Workplane("XY").polyline(lr_tri + [lr_tri[0]]).close().extrude(extrude_height)
)

# Now profile is the plate
plate = profile

# Rotate -90 deg about Z and translate to center at (0.605354, -0.75, 0)
plate = plate.rotate((0,0,0), (0,0,1), -90)
plate = plate.translate((0.605354, -0.75, 0))

# Export to STL
plate.val().exportStl("CoT_RS.stl")
