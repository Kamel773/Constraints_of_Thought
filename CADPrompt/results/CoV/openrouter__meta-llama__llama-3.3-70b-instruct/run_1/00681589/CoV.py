import cadquery as cq
points = [(0, 0.07722659), (1489577, 0.03904715), (7129721, 0.03904715), (1778815, 0.01070181), (0.05105054, -0.0378901), (0, -0.0083879), (-539429, 0.03470857), (-2183747, 0.006074), (-7071871, 0.02429601), (-1865585, 0.036444), (0.0, 0.0772265)]
result = (cq.Workplane('XY').polyline(points).close().extrude(634998086654784))
scaled_result = result.scale(9.711714302145034)
scaled_result.val().exportStl('CoV.stl')