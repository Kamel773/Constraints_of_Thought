import cadquery as cq

diameter_large = 0.485133
radius_large = diameter_large / 2
radius_small = 0.157385 / 2
distance = 0.993343 - radius_large - radius_small

# Create the two circles
outer_circle = cq.Workplane('XY').circle(radius_large).extrude(0.001)
inner_circle = cq.Workplane('XY').moveTo(distance, 0).circle(radius_small).extrude(0.001)

circles = outer_circle.union(inner_circle)

# Create the lines connecting the circles
connector = (cq.Workplane('XY').moveTo(0, radius_large).lineTo(distance, radius_small).lineTo(distance, -radius_small).lineTo(0, -radius_large).close())

# Extrude the connector to create a 3D shape
extruded_connector = connector.extrude(0.243343)

# Combine the extruded connector and the circles into a single shape
result = extruded_connector.union(circles)

# Export the result as an STL file
result.val().exportStl('CoV.stl')