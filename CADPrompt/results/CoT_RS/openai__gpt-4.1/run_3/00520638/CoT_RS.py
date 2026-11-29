import cadquery as cq

# Parameters
data = {
    'base_length': 1.10769,
    'base_width': 0.474725,
    'base_height': 0.18989,
    'cyl_diam': 1.10769/2,
    'cyl_height': 0.474725,
    'connector_height': 0.474725/2,
    'inner_cyl_diam': 0.194358,
    'arm_points': [
        (0, 0.316484),
        (-0.056, 0.483119),
        (1.10769/2, 0.613244),
        (1.10769/2, 0.434708)
    ]
}

# 1. Base box
base = cq.Workplane("XY").box(
    data['base_length'], data['base_width'], data['base_height'], centered=(True, True, False))

# 2. Cylinder on top, partially protruding
cyl_x_offset = (data['base_length']/2 - data['cyl_diam']/2) * 0.5  # adjust as needed for 'partially protrudes'
cylinder = (
    cq.Workplane("XY")
    .workplane(offset=data['base_height'])
    .center(cyl_x_offset, 0)
    .circle(data['cyl_diam']/2)
    .extrude(data['cyl_height'])
)

# 3. Connector box on top of cylinder
connector = (
    cq.Workplane("XY")
    .workplane(offset=data['base_height'] + data['cyl_height'])
    .center(cyl_x_offset, 0)
    .box(
        data['cyl_diam'], data['cyl_diam'], data['connector_height'],
        centered=(True, True, False)
    )
)

# 4. Subtract inner cylinder
inner_cyl = (
    cq.Workplane("XY")
    .workplane(offset=data['base_height'])
    .center(cyl_x_offset, 0)
    .circle(data['inner_cyl_diam']/2)
    .extrude(data['cyl_height'] + data['connector_height'] + 0.1)
)

# 5. Subtract inner box (cuts through the center of cylinder and connector)
inner_box = (
    cq.Workplane("XY")
    .workplane(offset=data['base_height'])
    .center(cyl_x_offset, 0)
    .box(
        data['inner_cyl_diam'], data['cyl_diam'], data['cyl_height'] + data['connector_height'] + 0.1,
        centered=(True, True, False)
    )
)

# 6. Arm shape extruded along width
arm_wplane = cq.Workplane("XY").workplane(offset=0)
arm_sketch = arm_wplane.polyline(data['arm_points']).close()
arm = (
    arm_sketch
    .extrude(data['base_width'], both=False)
)

# 7. Combine all parts, subtract inner features
assembly = base.union(cylinder).union(connector)
assembly = assembly.cut(inner_cyl).cut(inner_box)
assembly = assembly.union(arm)

# 8. Apply any required rotation/translation (example: align bottom to Z=0)
# For this example, no further rotation/translation is specified beyond those above.

# 9. Export STL
assembly.val().exportStl("CoT_RS.stl")
