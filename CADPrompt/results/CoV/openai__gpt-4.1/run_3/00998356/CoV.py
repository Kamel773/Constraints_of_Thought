import cadquery as cq

# Parameters
base_len = 1.19143
height = 0.85714
base_y = 0
left_x = -base_len / 2
right_x = base_len / 2
fillet_r = 0.094286
tri_pts = [(left_x, base_y), (right_x, base_y), (0, height)]
top_flat_y = height
thickness = 0.085714
hole_d = 0.094286

def triangle_wire(points):
    """Create a closed wire from triangle points"""
    result = cq.Workplane('XY').polyline([points[0], points[1], points[2], points[0]]).close()
    return result

# Create the triangle and extrude it to make a solid
w = triangle_wire(tri_pts).extrude(thickness)

# Fillet the side edges (excluding the bottom/base edge)
w = w.edges('|Z and (<Y or >Y)').fillet(fillet_r)

# Holes
offset = 0.13
base_hole_y = base_y + offset
base_hole_x_off = (base_len / 2) - offset
top_hole_y = top_flat_y - offset

# Add 3 holes on the bottom corners and top
w = w.faces('>Z').workplane(offset=0).pushPoints([
    (-base_hole_x_off, base_hole_y),
    (base_hole_x_off, base_hole_y),
    (0, top_hole_y)
]).hole(hole_d)

# Add slot at the top
slot_w = 0.25
slot_h = 0.10
slot_x = 0
slot_y = top_flat_y - slot_h/2
w = w.faces('>Z').workplane().center(slot_x, slot_y).rect(slot_w, slot_h).cutBlind(-thickness)

# Add cylindrical hole
cyl_hole_d = 0.15
cyl_hole_y = base_y + 0.18
w = w.faces('>Z').workplane().center(0, cyl_hole_y).hole(cyl_hole_d)

# Export STL
w.val().exportStl('CoV.stl')