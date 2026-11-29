import cadquery as cq
length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25
hole_diameter = 0.3
hole_radius = hole_diameter / 2
hole_pad = -0.639071
solid = cq.Workplane('XY').rect(length, width).extrude(height)
rect_vertices = [(-length/2, -width/2), (length/2, -width/2)]
def edge_at_vertex_filter(edge, vertices=rect_vertices):
    for v in edge.Vertices():
        if (round(v.X, 5), round(v.Y, 5)) in vertices:
            return True
    return False
solid = solid.edges(edge_at_vertex_filter).fillet(fillet_radius)
hole_y = -width/2 + hole_pad
hole_x1 = -length/2 + hole_pad
hole_x2 = length/2 + hole_pad
holes = solid.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(hole_x1, hole_y), (hole_x2, hole_y)]).hole(hole_diameter)
holes.val().exportStl("MCTS_with_CoT.stl")