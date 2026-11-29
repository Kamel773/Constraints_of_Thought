import cadquery as cq
import math

side = 0.929516
height = (math.sqrt(3)/2) * side
semicirc_diam = 0.619677
semicirc_radius = semicirc_diam / 2
extrude_h = 0.3

# Define triangle vertices
v1 = (0, -height/3)
v2 = (-side/2, height*2/3)
v3 = (side/2, height*2/3)

# Build triangle profile and extrude to get a solid
triangle = cq.Workplane('XY').polyline([v1, v2, v3, v1]).close().extrude(extrude_h)

# Semicircle to cut: make a workplane at the right location, draw the semicircle and extrude up (cutting solid)
semicirc_center = v1
semicircle = (
    cq.Workplane('XY')
      .moveTo(semicirc_center[0], semicirc_center[1] + semicirc_radius)
      .threePointArc((semicirc_center[0] + semicirc_radius, semicirc_center[1]), (semicirc_center[0], semicirc_center[1] - 0.00001))
      .threePointArc((semicirc_center[0] - semicirc_radius, semicirc_center[1]), (semicirc_center[0], semicirc_center[1] + semicirc_radius))
      .close()
      .extrude(extrude_h + 0.01)
)

# Cut the semicircle from the triangle solid
profile = triangle.cut(semicircle)

# Export the result as STL
profile.val().exportStl('CoV.stl')