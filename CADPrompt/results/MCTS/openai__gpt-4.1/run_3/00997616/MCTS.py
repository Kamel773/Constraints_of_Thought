import cadquery as cq

# Dimensions
rect_width = 1.30586
rect_height = 0.616516
triangle_total_height = 1.25576
extrude_height = 0.023051
corner_cut_base = 0.019678
corner_cut_height = 0.101205

# Compute the height of the top isosceles triangle
iso_triangle_height = triangle_total_height - rect_height

# Start a 2D sketch on the XY plane
plate = cq.Workplane("XY")

# Draw base rectangle (centered at origin) and isosceles triangle on top in one wire
# The base of the triangle aligns with the top edge of the rectangle
rect_ll = (-rect_width/2, -rect_height/2)
rect_lr = ( rect_width/2, -rect_height/2)
rect_ur = ( rect_width/2,  rect_height/2)
rect_ul = (-rect_width/2,  rect_height/2)
triangle_apex = (0, rect_height/2 + iso_triangle_height)

# Make the profile
plate = plate.polyline([
    rect_ll,
    rect_lr,
    rect_ur,
    triangle_apex,
    rect_ul,
    rect_ll
]).close()

# Extrude the 2D profile
solid = plate.extrude(extrude_height)

# Cut small triangles from bottom-left and bottom-right corners
# Bottom-left triangle points
bl_p1 = (-rect_width/2, -rect_height/2)
bl_p2 = (bl_p1[0] + corner_cut_base, -rect_height/2)
bl_p3 = (bl_p1[0], -rect_height/2 + corner_cut_height)
# Bottom-right triangle points
br_p1 = (rect_width/2, -rect_height/2)
br_p2 = (br_p1[0] - corner_cut_base, -rect_height/2)
br_p3 = (br_p1[0], -rect_height/2 + corner_cut_height)

# Cut the triangles after extrusion, as they are 3D features
tri_cut_bl = (
    cq.Workplane("XY")
    .polyline([bl_p1, bl_p2, bl_p3]).close()
    .extrude(extrude_height)
)
tri_cut_br = (
    cq.Workplane("XY")
    .polyline([br_p1, br_p2, br_p3]).close()
    .extrude(extrude_height)
)

solid = solid.cut(tri_cut_bl)
solid = solid.cut(tri_cut_br)

# Rotate by -90 degrees around Z-axis
solid = solid.rotate((0, 0, 0), (0, 0, 1), -90)

# Move to center at (0.605354, -0.75, 0)
solid = solid.translate((0.605354, -0.75, 0))

# Export the result
solid.val().exportStl("MCTS.stl")