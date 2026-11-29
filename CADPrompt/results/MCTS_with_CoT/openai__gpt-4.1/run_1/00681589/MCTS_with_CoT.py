import cadquery as cq
from OCP.gp import gp_Trsf, gp_Pnt
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform

star_points = [
    (0, 0.07722659),
    (0.01489577, 0.03904715),
    (0.07129721, 0.03904715),
    (0.01778815, 0.01070181),
    (0.05105054, -0.0378901),
    (0, -0.0083879),
    (-0.0539429, -0.03470857),
    (-0.02183747, 0.006074),
    (-0.07071871, 0.02429601),
    (-0.01865585, 0.036444),
    (0.0, 0.0772265)
]

star = cq.Workplane("XY").polyline(star_points).close()
extruded = star.extrude(0.0634998086654784)
scale_factor = 9.711714302145034

def scale_solid(cq_obj, factor):
    trsf = gp_Trsf()
    trsf.SetScale(gp_Pnt(0, 0, 0), factor)
    scaled_shape = BRepBuilderAPI_Transform(cq_obj.val().wrapped, trsf, True).Shape()
    return cq.Workplane("XY").newObject([scaled_shape])

scaled_star = scale_solid(extruded, scale_factor)
cq.exporters.export(scaled_star, "MCTS_with_CoT.stl")