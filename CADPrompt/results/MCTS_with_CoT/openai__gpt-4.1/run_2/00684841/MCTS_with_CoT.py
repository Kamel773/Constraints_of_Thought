import cadquery as cq
import math

outer_radius = 0.18
inner_radius = 0.178
sector_angle_deg = 40
sector_angle_rad = math.radians(sector_angle_deg)
extrude_width = 0.0075
extrude_length = 0.750037
extrude_center_x = -0.00375
extrude_center_y = 0

sector = (
    cq.Workplane('YZ')
    .moveTo(0, 0)
    .radiusArc((outer_radius * math.sin(sector_angle_rad), outer_radius * math.cos(sector_angle_rad)), outer_radius)
    .threePointArc((inner_radius * math.sin(sector_angle_rad), inner_radius * math.cos(sector_angle_rad)), (0, inner_radius))
    .close()
)

path = (
    cq.Workplane('XY')
    .center(extrude_center_x, extrude_center_y)
    .lineTo(0, extrude_length / 2)
    .lineTo(0, -extrude_length / 2)
    .close()
    .center(0, extrude_length / 2)
)
# Actually, for sweep, use a straight edge as a Workplane path
path_wire = cq.Workplane('XY').center(extrude_center_x, extrude_center_y).lineTo(extrude_center_x, extrude_center_y + extrude_length).val()

solid = sector.sweep(path_wire, multisection=False, isFrenet=True)

final_obj = (
    solid
    .translate((0.180047, -0.375015, 0))
    .rotate((0, 0, 0), (0, 0, 1), 180)
)

final_obj.val().exportStl("MCTS_with_CoT.stl")