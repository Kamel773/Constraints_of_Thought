import cadquery as cq
points = [(-0.215997, -0.071707), (0.283196/2 - 0.086266, -0.571139/2 + 0.128415), (0.283196/2 + 0.154673, 0.571139/2 - 0.103869), (0.283196/3 - 0.094331, 0.571139 - 0.45031)]
result = cq.Workplane('XY').polyline(points).close().extrude(0.493701)
prism = cq.Workplane('XY').box(0.1323, 0.78659, 0.203642).rotate(cq.Vector(0,0,1), 41.7)
prism = prism.translate((0.223543, -0.361526, 0.301748))
result = result.union(prism)
result.val().exportStl('CoV.stl')