import cadquery as cq

cq.Workplane('XY').polyline([(-0.215997, -71707), (0.283196/2 - 0.086266, -0.571139/2+ 0.128415), (0.283196/2 + 0.154673, 0.571139/2- 0.103869), (0.283196/3 - 0.094331, 0.571139 - 0.45031)]).close().extrude(0.493701).union(
    cq.Workplane('XY').box(0.1323, 0.78659, 0.203642).rotate(cq.Vector(0,0,1), -41.7, 0).translate((0.223543,0.361526, 0.301748))
).val().exportStl('CoV.stl')