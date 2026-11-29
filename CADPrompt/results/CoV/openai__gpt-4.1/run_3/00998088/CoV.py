import cadquery as cq

length = 1.5
width = 0.413793
height = 0.031034
cut_len = (length - 1.28276) / 2
cut_wid = width - 0.31034
fillet_rad = 0.025

base = cq.Workplane('XY').rect(length, width).extrude(height)
x_off = (length / 2) - (cut_len / 2)

def rounded_rect(w, h, fillet, left=True):
    wp = cq.Workplane('XY')
    # Draw rectangle using polyline and fillet afterward
    p0 = (-w / 2, -h / 2)
    p1 = (w / 2, -h / 2)
    p2 = (w / 2, h / 2)
    p3 = (-w / 2, h / 2)
    pts = [p0, p1, p2, p3]
    wp = wp.moveTo(*pts[0])
    for i in range(4):
        next_pt = pts[(i+1)%4]
        wp = wp.lineTo(next_pt[0], next_pt[1])
    wp = wp.close()
    # Fillet only selected corners
    if left:
        fillet_idxs = [0, 3]
    else:
        fillet_idxs = [1, 2]
    # The .filter() method expects a single-parameter lambda (edge), idx can be simulated with enumerate
    # So we'll collect the edges, filter by index, then fillet
    edges = wp.edges().vals()
    edges_to_fillet = [edges[i] for i in fillet_idxs]
    wp = wp.edges(lambda e: e in edges_to_fillet).fillet(fillet)
    return wp

# Create the cutouts on a shared workplane, extrude them, and cut from the base
cut1 = rounded_rect(cut_len, cut_wid, fillet_rad, left=True).center(-x_off, 0)
cut2 = rounded_rect(cut_len, cut_wid, fillet_rad, left=False).center(x_off, 0)
cutouts = cut1.union(cut2)
cutouts = cutouts.extrude(height * 2)

result = base.cut(cutouts)

result.val().exportStl("CoV.stl")