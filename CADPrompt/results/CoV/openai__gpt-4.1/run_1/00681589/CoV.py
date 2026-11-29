import cadquery as cq

pts = [
    (0, 0.07722659), (0.01489577, 0.03904715), (0.07129721, 0.03904715), (0.01778815, 0.01070181),
    (0.05105054, -0.0378901), (0, -0.0083879), (-0.0539429, -0.03470857), (-0.02183747, 0.006074),
    (-0.07071871, 0.02429601), (-0.01865585, 0.036444), (0.0, 0.07722659)
]
# Create the 2D shape and extrude
result = cq.Workplane('XY').polyline(pts).close().extrude(0.0634998086654784)
# Apply scaling using a single uniform float as required by CQ
scaled_val = result.val().scale(9.711714302145034)
# Export the scaled shape as STL using the .val().exportStl() method
scaled_val.exportStl("CoV.stl")