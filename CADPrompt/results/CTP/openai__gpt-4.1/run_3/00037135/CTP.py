import cadquery as cq
# Create the initial 2D profile and extrude
result = (
    cq.Workplane('XY')
    .polyline([(-0.05430806,0.05735744),(-0.05430806,-0.05851911),(-0.04704762,-0.05851911),(-0.0383351,-0.00217813),(0.00232334,-0.00217813),(0.0116167,-0.06200412),(0.01742505,-0.06200412),(0.01452087,0.01030982),(-0.02875133,0.01030982),(-0.0450147,0.05735744),(-0.05430806,0.05735744)])
    .close()
    .extrude(0.1016)
    .rotate((0,0,0), (1,0,0), -90)
    .rotate((0,0,0), (0,0,1), -90)
)
# Apply scaling to the solid using scale from cadquery's Shape object
global_scale = (7.38186180173805, 7.38186180173805, 7.38186180173805)
scaled_shape = result.val().scale(*global_scale)
# Export to STL
scaled_shape.exportStl('CTP.stl')