import cadquery as cq

dimensions = {
    'length': 1.10769,
    'width': 0.474725,
    'height': 0.18989,
    'cylinder_diameter': 1.10769 / 2,
    'cylinder_height': 0.474725,
    'connector_height': 0.474725 / 2,
    'inner_cylinder_diameter': 0.194358
}

# Create the base box
base = cq.Workplane('XY').box(dimensions['length'], dimensions['width'], dimensions['height'])

# Create the cylinder
cylinder = cq.Workplane('XY').circle(dimensions['cylinder_diameter'] / 2).extrude(dimensions['cylinder_height'])

# Translate the cylinder to be on top of the base
cylinder = cylinder.translate((0, 0, dimensions['height']))

# Create the connector box
connector = cq.Workplane('XY').circle(dimensions['cylinder_diameter'] / 2).extrude(dimensions['connector_height'])

# Translate the connector box to be on top of the cylinder
connector = connector.translate((0, 0, dimensions['height'] + dimensions['cylinder_height']))

# Create the inner cylinder
inner_cylinder = cq.Workplane('XY').circle(dimensions['inner_cylinder_diameter'] / 2).extrude(dimensions['cylinder_height'] + dimensions['connector_height'] + dimensions['height'])

# Create the inner box
inner_box = cq.Workplane('XY').box(dimensions['inner_cylinder_diameter'], dimensions['inner_cylinder_diameter'], dimensions['cylinder_height'] + dimensions['connector_height'] + dimensions['height'])

# Create the arm
arm = cq.Workplane('XY').polyline([(0, 0.316484), (-0.056, 0.483119), (dimensions['length']/2, 0.613244), (dimensions['length']/2, 0.434708)]).close().extrude(dimensions['width'])

# Translate the arm to be on the side of the base
arm = arm.translate((0, -dimensions['width']/2, dimensions['height']))

# Combine the shapes
result = (base.union(cylinder).union(connector).union(arm)).cut(inner_cylinder).cut(inner_box)

# Export the result
result.val().exportStl("MCTS_with_Const.stl")