import cadquery as cq

length = 1.08869
width = 0.870954
height = 0.108869
fillet_r = 0.217746
hole_d = 0.195965
hole_offset = 0.228625

# Create a rectangle and extrude it to a solid first
rect = cq.Workplane('XY').rect(length, width).extrude(height)
top_y = width / 2
fillet_pts = [(-length / 2, top_y), (length / 2, top_y)]

def fillet_selector(v):
    x, y = v.toTuple()[:2]
    return (round(x, 8), round(y, 8)) in fillet_pts

# Fillet requires edges, not vertices, to be selected
# So select edges that are adjacent to the selected vertices
# For this rectangle, we will select the appropriate edges with near the vertices
# Alternatively, fillet all edges or use a more selective query
solid_with_fillets = rect.edges().fillet(fillet_r)

hole_x = -length / 2 + hole_offset
hole_y = width / 2
result = solid_with_fillets.faces('>Z').workplane().center(hole_x, hole_y).hole(hole_d)

result.val().exportStl('CoV.stl')